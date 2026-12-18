import cv2
import pathlib as Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "face_detection_yunet_2023mar.onnx"

def blur_faces(input_path, output_path):
    image = cv2.imread(str(input_path))

    if image is None:
        raise FileNotFoundError(f"Could not load {input_path}")

    face_model = cv2.CascadeClassifier( cv2.data.haarcascades + "haarcascade_frontalface_default.xml") # type: ignore
    if face_model.empty():
        raise RuntimeError("face model could not be found")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)
    faces = face_model.detectMultiScale(gray, scaleFactor=1.15, minNeighbors=3, minSize=(20, 20))

    print(f"Detected {len(faces)} faces")

    for (x, y, w, h) in faces:
        face = image[y:y+h, x:x+w]
        blurred = cv2.GaussianBlur(face, (99, 99), 30)
        image[y:y+h, x:x+w] = blurred

    if not cv2.imwrite(output_path, image):
        raise RuntimeError("Could not save output image")

    return len(faces)

if __name__ == "__main__":
    count = blur_faces("input.jpg", "output.jpg")
    print(f"Finished! Blurred {count} faces.")
