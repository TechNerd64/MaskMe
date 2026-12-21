# Library Imports
import cv2
import sys
import numpy as np
from pathlib import Path

# Local Imports
from compute import blur_faces

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "face_detection_yunet_2023mar.onnx"

def process_image(image_path):
    image = cv2.imread(str(image_path))
    
    if image is None:
        raise FileNotFoundError(f"Could not load {image_path}")
    count, out_image = blur_faces(image, MODEL_PATH)
    return count, out_image

if __name__ == "__main__":
    if (len(sys.argv) < 2):
        print("Usage: python main.py <file_type> <added_tags>")
        sys.exit(1)
    else:
        mode = str(sys.argv[1])
        flag = sys.argv[2:]
        print(f"Mode: '{mode}'  Flag: '{flag}'")

    count, output_image = process_image(BASE_DIR / "input.jpg")
    if not cv2.imwrite(str("output.jpg"), output_image):
        raise RuntimeError("Could not save output")
    print(f"Detected {count} faces")
