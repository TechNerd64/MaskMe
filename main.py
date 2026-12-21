# Library Imports
import cv2
import math
import numpy as np
from pathlib import Path

# Local Imports
from compute import blur_faces

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "face_detection_yunet_2023mar.onnx"

def image_process(image_path):
    image = cv2.imread(str(image_path))
    
    if image is None:
        raise FileNotFoundError(f"Could not load {image_path}")
    count, out_image = blur_faces(image, MODEL_PATH)
    return count, out_image

if __name__ == "__main__":
    count, output_image = image_process(BASE_DIR / "input.jpg")
    if not cv2.imwrite(str("output.jpg"), output_image):
        raise RuntimeError("Could not save output")
    print(f"Detected {count} faces")
