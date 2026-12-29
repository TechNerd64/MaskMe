import cv2
import math
import numpy as np

detector = None
license_detector = None

def initialize_detector(model_path, license_model):
    global detector, license_detector
    detector = cv2.FaceDetectorYN.create(
            str(model_path),
            "",
            (320, 320),
            0.6,
            0.3,
            5000
        )

    license_detector = cv2.dnn.readNetFromONNX(
        str(license_model)
    )


def get_blur_kerns(width, height, strength=0.4):
    size = int(min(width, height) * strength)
    size = max(3, size)
    if size % 2 == 0:
        size += 1

    return size


def blur_faces(input_image):
    global detector
    image = input_image

    height, width = image.shape[:2]

    # Detect Faces
    if detector is None:
        raise RuntimeError("Detector has not been initialized")

    detector.setInputSize((width, height))
    retval, faces = detector.detect(image)

    if faces is None:
        faces = []

    # Blur Found Faces
    for face in faces:
        x, y, w, h = face[:4].astype(int) # type: ignore

        # grab facial landmarks
        right_eye = face[4:6] # type: ignore
        left_eye = face[6:8] # type: ignore

        # Find Eyes
        dx = left_eye[0] - right_eye[0]
        dy = left_eye[1] - right_eye[1]

        angle = math.degrees(math.atan2(dy, dx))
        padding_x = int(w * 0.20)
        padding_y = int(h * 0.20)

        x1 = max(0, x - padding_x)
        y1 = max(0, y - padding_y)
        x2 = min(width, x + w + padding_x)
        y2 = min(height, y + h + padding_y)

        region = image[y1:y2, x1:x2]

        # Create face mask
        mask = np.zeros(region.shape[:2], dtype=np.uint8)

        center = (
            x + w // 2 - x1,
            y + h // 2 - y1
        )

        # Rounded, rotated facial mask
        axes = (
            int(w * 0.58),
            int(h * 0.62)
        )

        cv2.ellipse(
            mask,
            center,
            axes,
            angle,
            0,
            360,
            255,
            -1
        )

        feather_size = max(3, int(min(w, h) * 0.12))
        if feather_size % 2 == 0:
            feather_size += 1

        mask = cv2.GaussianBlur(
            mask,
            (feather_size, feather_size),
            0
        )

        # Blur image region
        region_height, region_width = region.shape[:2]

        pixel_size = max(1, min(region_width, region_height) // 8)

        # Pixelise Face Before Blur
        small = cv2.resize(
            region,
            (
                max(1, region_width // pixel_size),
                max(1, region_height // pixel_size)
            ),
            interpolation=cv2.INTER_LINEAR
        )
        pixelated = cv2.resize(
            small,
            (region_width, region_height),
            interpolation=cv2.INTER_NEAREST
        )

        blur_kernal = get_blur_kerns(region_width, region_height, 1)
        blurred = cv2.GaussianBlur(
            pixelated,
            (blur_kernal, blur_kernal),
            0
        )

        alpha = mask.astype(np.float32) / 255.0
        alpha = alpha[:, :, np.newaxis]

        blended = (
            region.astype(np.float32) * (1 - alpha) +
            blurred.astype(np.float32) * alpha
        )

        image[y1:y2, x1:x2] = blended.astype(np.uint8)


    return len(faces), image



def license_plate_blur(image, input_size=640, confidence_threshold=0.35):
    global license_detector

    if license_detector is None:
        raise RuntimeError("License plate detector model has not been initialized")

    if image is None or image.size == 0:
        raise ValueError("Invalid image")

    output_image = image.copy()
    height, width = image.shape[:2]

    scale = min(input_size / width, input_size / height)

    new_width = int(round(width * scale))
    new_height = int(round(height * scale))

    resized = cv2.resize(
        image,
        (new_width, new_height),
        interpolation=cv2.INTER_LINEAR
    )

    # Pad image
    padx = (input_size - new_width) // 2
    pady = (input_size - new_height) // 2

    padded = cv2.copyMakeBorder(
        resized,
        pady,
        input_size - new_height - pady,
        padx,
        input_size - new_width - padx,
        cv2.BORDER_CONSTANT,
        value=(114, 114, 114)
    )

    # Run YOLO ONNX model
    blob = cv2.dnn.blobFromImage(
        padded,
        scalefactor=1 / 255.0,
        size=(input_size, input_size),
        swapRB=True,
        crop=False
    )

    license_detector.setInput(blob)
    predictions = license_detector.forward()
    predictions = np.squeeze(predictions)

    if predictions.ndim != 2:
        raise ValueError(f"Unexpected YOLO output shape: {predictions.shape}")

    if predictions.shape[0] < predictions.shape[1]:
        predictions = predictions.T

    # Extract bounding boxes
    boxes = []
    confidences = []

    for prediction in predictions:
        confidence = float(np.max(prediction[4:]))

        if confidence < confidence_threshold:
            continue

        center_x, center_y, box_width, box_height = prediction[:4]

        x1 = center_x - box_width / 2
        y1 = center_y - box_height / 2
        x2 = center_x + box_width / 2
        y2 = center_y + box_height / 2

        # Restore original image coordinates
        x1 = int((x1 - padx) / scale)
        y1 = int((y1 - pady) / scale)
        x2 = int((x2 - padx) / scale)
        y2 = int((y2 - pady) / scale)

        # Clamp coordinates
        x1 = max(0, min(x1, width))
        y1 = max(0, min(y1, height))
        x2 = max(0, min(x2, width))
        y2 = max(0, min(y2, height))

        box_width = x2 - x1
        box_height = y2 - y1

        if box_width <= 0 or box_height <= 0:
            continue

        boxes.append([x1, y1, box_width, box_height])
        confidences.append(confidence)

    # Non-maximum suppression
    indices = cv2.dnn.NMSBoxes(
        boxes,
        confidences,
        confidence_threshold,
        0.45
    )

    count = 0

    if len(indices) > 0:
        for index in np.array(indices).flatten():
            x, y, w, h = boxes[index]

            region = output_image[y:y+h, x:x+w]
            blur_kernal = get_blur_kerns(w, h, 1)
            blurred = cv2.GaussianBlur(region, (blur_kernal, blur_kernal), 0)

            output_image[y:y+h, x:x+w] = blurred
            count += 1

    return count, output_image
