## Hand Tracking Finger Counter

![Preview](test.gif)

### Overview
This project is a real-time hand tracking finger counter built with OpenCV and `cvzone`. It uses a webcam feed to detect one hand and count how many fingers are extended, displaying a simple on-screen UI with the live count and status.

### Features
- Real-time hand detection (single hand)
- Accurate finger extension counting (thumb-aware for left/right hand)
- Clean on-screen UI with status and live overlay

### Requirements
- Python 3.8+
- A webcam
- Packages:
  - `opencv-python`
  - `cvzone`
  - `numpy`

Install dependencies:

```bash
pip install opencv-python cvzone numpy
```

### Run

```bash
python handtack.py
```

### How it works
- Uses `cvzone.HandTrackingModule.HandDetector` to find 21 hand landmarks.
- Counts fingers by comparing fingertip and PIP joint positions. The thumb is handled differently for left/right hand orientation.
- Renders a UI panel with the current count and detection status.

### Controls
- Press `q` to quit.

### Troubleshooting
- If no window appears, ensure your webcam is connected and not in use by other apps.
- If detection is unstable, ensure good lighting and keep your hand within the camera frame.
- On some systems you may need to install `opencv-contrib-python` instead of `opencv-python`.

### Notes
- The preview GIF `test.gif` is included for demonstration. Runtime performance depends on your hardware.


