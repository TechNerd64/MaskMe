import cv2
import math
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "face_detection_yunet_2023mar.onnx"

def blur_faces(input_path, output_path, model_path):
    image = cv2.imread(str(input_path))

    if image is None:
        raise FileNotFoundError(f"Could not load {input_path}")

    height, width = image.shape[:2]

    # Detect Faces
    detector = cv2.FaceDetectorYN.create(
        str(model_path),
        "",
        (width, height),
        0.6,
        0.3,
        5000
    )
    retval, faces = detector.detect(image)

    if faces is None:
        faces = []
    print(f"Detected {len(faces)} faces!")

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

        pixel_size = 15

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

        blurred = cv2.GaussianBlur(
            pixelated,
            (99, 99),
            30
        )

        alpha = mask.astype(np.float32) / 255.0
        alpha = alpha[:, :, np.newaxis]

        blended = (
            region.astype(np.float32) * (1 - alpha) +
            blurred.astype(np.float32) * alpha
        )

        image[y1:y2, x1:x2] = blended.astype(np.uint8)
        

    if not cv2.imwrite(str(output_path), image):
        raise RuntimeError("Could not save output")


    return len(faces)

if __name__ == "__main__":
    count = blur_faces(
        BASE_DIR / "input.jpg",
        BASE_DIR / "output.jpg",
        MODEL_PATH)
    print(f"Finished! Blurred {count} faces.")
