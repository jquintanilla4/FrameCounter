# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "questionary",
#     "opencv-python",
#     "pyperclip",
# ]
# ///

import sys
import pyperclip
import questionary
import cv2
from pathlib import Path


def get_video_info(video_path: str) -> tuple[int, float] | None:
    """Extract frame count and frame rate from a video file."""
    path = video_path.strip().strip("'\"")

    if not Path(path).exists():
        return None

    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        return None

    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    frame_rate = cap.get(cv2.CAP_PROP_FPS)
    cap.release()

    return frame_count, frame_rate


def main():
    print("\n🎬 Frame Counter\n")

    while True:
        video_path = questionary.text(
            "Drag and drop a video file here (or type 'quit' to exit):"
        ).ask()

        if video_path is None or video_path.lower() == "quit":
            print("Goodbye!")
            sys.exit(0)

        result = get_video_info(video_path)

        if result is None:
            print("\n❌ Could not read video file. Please check the path and try again.\n")
            continue

        frame_count, frame_rate = result
        duration = frame_count / frame_rate if frame_rate > 0 else 0

        print(f"\n{'─' * 40}")
        print(f"📊 Video Info:")
        print(f"   Frame Count: {frame_count:,}")
        print(f"   Frame Rate:  {frame_rate:.2f} fps")
        print(f"   Duration:    {duration:.2f} seconds")
        print(f"{'─' * 40}\n")

        action = questionary.select(
            "What would you like to do?",
            choices=[
                "Copy frame count to clipboard",
                "Copy frame rate to clipboard",
                "Analyze another video",
                "Quit"
            ]
        ).ask()

        if action is None or action == "Quit":
            print("Goodbye!")
            sys.exit(0)
        elif action == "Copy frame count to clipboard":
            pyperclip.copy(str(frame_count))
            print(f"✅ Copied '{frame_count}' to clipboard!\n")
        elif action == "Copy frame rate to clipboard":
            pyperclip.copy(f"{frame_rate:.2f}")
            print(f"✅ Copied '{frame_rate:.2f}' to clipboard!\n")
        # "Analyze another video" just continues the loop


if __name__ == "__main__":
    main()
