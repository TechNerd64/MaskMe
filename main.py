import cv2
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "face_detection_yunet_2023mar.onnx"

def blur_faces(input_path, output_path):
    image = cv2.imread(str(input_path))

    if image is None:
        raise FileNotFoundError(f"Could not load {input_path}")

    height, width = image.shape[:2]

    # Detect Faces
    detector = cv2.FaceDetectorYN.create(
        str(MODEL_PATH),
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
        x1 = max(0, x - int(w * 0.10))
        y1 = max(0, y - int(h * 0.10))
        x2 = min(width, x + w + int(w * 0.10))
        y2 = min(height, y + h + int(h * 0.10))
        region = image[y1:y2, x1:x2]

        blurred = cv2.GaussianBlur(
            region,
            (99, 99),
            30
        )

        image[y1:y2, x1:x2] = blurred

    if not cv2.imwrite(str(output_path), image):
        raise RuntimeError("Could not save output")


    return len(faces)

if __name__ == "__main__":
    count = blur_faces(
        BASE_DIR / "input.jpg",
        BASE_DIR / "output.jpg")
    print(f"Finished! Blurred {count} faces.")
