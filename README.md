# Frame Counter

A simple TUI tool to quickly get frame count and frame rate from video files.

## Requirements

- Python 3.10+
- [UV](https://docs.astral.sh/uv/) package manager

## Usage

```bash
uv run frame_counter.py
```

UV automatically installs dependencies on first run—no venv setup needed.

## How It Works

1. Run the script
2. Drag and drop a video file into the terminal (or paste the path)
3. View the frame count, frame rate, and duration
4. Copy values to clipboard or analyze another video

## Dependencies

Managed automatically via inline script metadata:

- `questionary` - interactive prompts
- `opencv-python` - video analysis
- `pyperclip` - clipboard support
