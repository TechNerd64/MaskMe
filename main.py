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






# Main Loop
if __name__ == "__main__":
    if (len(sys.argv) < 2):
        print("Usage: python main.py <file_type> <added_tags>")
        sys.exit(1)
    else:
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

        
    else:
        print("Error: unknown flag detected")
