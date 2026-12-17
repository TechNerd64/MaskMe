import cv2

def blur_faces(input_path, output_path):
    image = cv2.imread(input_path)

    if image is None:
        raise FileNotFoundError(f"Could not load {input_path}")

    face_model = cv2.CascadeClassifier( cv2.data.haarcascades + "haarcascade_frontalface_default.xml") # type: ignore

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = face_model.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    print(f"Detected {len(faces)} faces")



if __name__ == "__main__":
    count = blur_faces("input.jpg", "output.jpg")
    print(f"Finished! Blurred {count} faces.")
