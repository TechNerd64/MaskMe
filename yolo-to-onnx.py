# This converts YOLO Model files to ONNX files which don't require HUGE pytorch dependencies
from ultralytics import YOLO

model = YOLO("models/license_plate_detector.pt")
model.export(format="onnx", imgsz=640)