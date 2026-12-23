# Library Imports
import cv2
import sys
import numpy as np
from pathlib import Path

# Local Imports
from compute import blur_faces, initialize_detector

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "face_detection_yunet_2023mar.onnx"

# Basic Image Processing
def process_image(image_path):
    image = cv2.imread(str(image_path))
    
    if image is None:
        raise FileNotFoundError(f"Could not load {image_path}")
    count, out_image = blur_faces(image)
    return count, out_image

# Basic Video Processing
def process_video(video_path):
    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        raise FileNotFoundError(f"Could not open video: {video_path}")

    frames = []
    total_faces = 0
     
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            count, output_frame = blur_faces(frame)

            frames.append(output_frame)
            total_faces += count
    finally:
        cap.release()

    return total_faces, frames


# Main Loop
if __name__ == "__main__":
    if (len(sys.argv) < 2):
        print("Usage: python main.py <file_type> <added_tags>")
        sys.exit(1)
    else:
        # Check and load all modes, flags, and load detector model
        mode = str(sys.argv[1])
        flags = sys.argv[2:]
        filename = str(sys.argv[-1])
        print(f"Mode: '{mode}'  Flag: '{flags}' File: '{filename}'")
        initialize_detector(MODEL_PATH)


    if "--image" in mode or "--img" in mode:
        if not filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            print("Error: invalid or missing image filename")
            sys.exit(1)

        count, output_image = process_image(BASE_DIR / filename)
        if not cv2.imwrite(str("output.jpg"), output_image):
            raise RuntimeError("Could not save output")
        print(f"Detected {count} faces")

    elif "--video" in mode or "--vid" in mode:
        if not filename.lower().endswith((".mp4", ".mov")):
                    print("Error: invalid or missing image filename")
                    sys.exit(1)

        process_video(filename)

        
    else:
        print("Error: unknown flag detected")
