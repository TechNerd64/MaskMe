
# Library Imports
import cv2
import subprocess
import sys
from pathlib import Path
from rich.progress import (
    Progress,
    BarColumn,
    TextColumn,
    TimeElapsedColumn,
    TimeRemainingColumn,
    MofNCompleteColumn
)

# Local Imports
from compute import blur_faces, initialize_detector, license_plate_blur


# Paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "face_detection_yunet_2023mar.onnx"
LICENSE_MODEL_PATH = BASE_DIR / "models" / "license_plate_detector.onnx"

# OpenCV Logging
cv2.utils.logging.setLogLevel(cv2.utils.logging.LOG_LEVEL_ERROR)


# Basic Image Processing
def process_image(image_path):
    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(f"Could not load {image_path}")

    count, out_image = blur_faces(image)
    license_count, final_img = license_plate_blur(out_image)

    return count, final_img


# Basic Video Processing
def process_video(video_path, flags=None, progress_callback=None):
    if flags is None:
        flags = []

    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        raise FileNotFoundError(f"Could not open video: {video_path}")

    # Data points
    frame_count = 0
    total_faces = 0
    total_plates = 0

    # Video Metadata
    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if fps <= 0 or width <= 0 or height <= 0:
        cap.release()
        raise RuntimeError("Invalid video metadata")

    # Create output ahead of time
    output_path = BASE_DIR / "output.mp4"

    codec = cv2.VideoWriter_fourcc(*"mp4v") # type: ignore
    writer = cv2.VideoWriter(
        str(output_path),
        codec,
        fps,
        (width, height)
    )

    if not writer.isOpened():
        cap.release()
        raise RuntimeError("Could not create output video!")

    # Processing Speed
    if "--fastest" in flags:
        downscale_rate = 3
    elif "--fast" in flags:
        downscale_rate = 2
    else:
        downscale_rate = 1

    try:
        while True:
            ret, frame = cap.read()

            if not ret:
                break

            original_height, original_width = frame.shape[:2]

            small_frame = cv2.resize(
                frame,
                (
                    max(1, original_width // downscale_rate),
                    max(1, original_height // downscale_rate)
                ),
                interpolation=cv2.INTER_AREA
            )

            count, blurred_frame = blur_faces(small_frame)
            license_count, output_image = license_plate_blur(blurred_frame)

            output_frame = cv2.resize(
                output_image,
                (original_width, original_height),
                interpolation=cv2.INTER_LINEAR
            )

            writer.write(output_frame)

            total_faces += count
            total_plates += license_count
            frame_count += 1

            # Progress Callback
            if progress_callback:
                progress_callback(frame_count, total_frames)

    finally:
        cap.release()
        writer.release()

    # Restore Original Audio
    temp_output_path = BASE_DIR / "temp_output.mp4"

    print("Processing Audio Stream with FFmpeg")

    subprocess.run([
        "ffmpeg",
        "-y",
        "-i", str(output_path),
        "-i", str(video_path),
        "-map", "0:v:0",
        "-map", "1:a?",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "20",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        "-loglevel", "error",
        "-hide_banner",
        str(temp_output_path)
    ], check=True)

    temp_output_path.replace(output_path)

    print(f"Processed {frame_count} frames")
    print(f"Detected and blurred {total_faces} faces")
    print(f"Detected and blurred {total_plates} license plates")
    print(f"Saved output to {output_path}")

    return total_faces


# CLI Entry Point
def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <file_type> <filename> <flags>")
        sys.exit(1)

    mode = str(sys.argv[1])
    flags = sys.argv[2:]
    filename = str(sys.argv[-1])

    print(f"Mode: '{mode}'  Flag: '{flags}' File: '{filename}'")

    # Initialize Detection Models
    initialize_detector(MODEL_PATH, LICENSE_MODEL_PATH)

    if "--image" in mode or "--img" in mode:
        if not filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            print("Error: invalid or missing image filename")
            sys.exit(1)

        count, output_image = process_image(BASE_DIR / filename)

        if not cv2.imwrite(str(BASE_DIR / "output.jpg"), output_image):
            raise RuntimeError("Could not save output")

        print(f"Detected {count} faces")
        print("Saved output to output.jpg")

    elif "--video" in mode or "--vid" in mode:
        if not filename.lower().endswith((".mp4", ".mov")):
            print("Error: invalid or missing video filename")
            sys.exit(1)

        # Rich Progress Bar
        with Progress(
            TextColumn("[bold cyan]Processing Video"),
            BarColumn(),
            MofNCompleteColumn(),
            TextColumn("•"),
            TimeElapsedColumn(),
            TextColumn("•"),
            TimeRemainingColumn()
        ) as progress:

            task = progress.add_task(
                "Processing",
                total=1
            )

            def update_progress(current, total):
                progress.update(
                    task,
                    completed=current,
                    total=total
                )

            process_video(
                BASE_DIR / filename,
                flags,
                progress_callback=update_progress
            )

    else:
        print("Error: unknown flag detected")
        sys.exit(1)


if __name__ == "__main__":
    main()
