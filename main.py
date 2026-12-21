# Library Imports
import cv2
import math
import numpy as np
from pathlib import Path

# Local Imports
from compute import blur_faces

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "face_detection_yunet_2023mar.onnx"

if __name__ == "__main__":
    count = blur_faces(
        BASE_DIR / "input.jpg",
        BASE_DIR / "output.jpg",
        MODEL_PATH)
    print(f"Finished! Blurred {count} faces.")
