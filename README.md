# Virtual Laptop Control Panel (OpenCV + MediaPipe + PyAutoGUI)

Control your laptop using **hand gestures** captured by your **webcam**. Real-time overlay (HUD) shows detected gestures and the actions being executed.

## Features
- **Hand tracking** with MediaPipe
- **Gesture recognition** (Open Palm, Fist, V sign, Thumbs Up/Down, Swipe Left/Right, Pinch)
- **Mouse control** using index fingertip
- **Virtual HUD overlay** with status and hints
- **Action mapping** via PyAutoGUI/Keyboard
- Optional **voice feedback** with `pyttsx3`

## Mappings (Default)
| Gesture | Action |
|--------|--------|
| **Index only** | Move mouse cursor |
| **Pinch (thumb + index)** | Left click |
| **Open palm** | Scroll up |
| **Fist** | Scroll down |
| **V sign (index+middle)** | Play/Pause (space) |
| **Swipe right** | Next tab (Ctrl+Tab) |
| **Swipe left** | Previous tab (Ctrl+Shift+Tab) |
| **Thumbs up** | Volume up (uses `keyboard` if available) |
| **Thumbs down** | Volume down (uses `keyboard` if available) |

> Tip: Hold a gesture to repeat (e.g., scroll). Swipes trigger once per gesture.

## Quick Start
1. Create and activate a virtual environment (recommended).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run:
   ```bash
   python main.py
   ```

## Hotkeys
- Press **Q** to quit.
- Press **M** to toggle cursor control (index-only mode).

## Notes
- On **Windows**, volume keys use the `keyboard` library. If it fails (permissions), the app falls back to safer alternatives.
- On **macOS/Linux**, media/system keys vary. The default actions are chosen to be cross-platform when possible.
- Grant screen control permissions if your OS asks.

## Files
- `main.py` — app entry
- `gestures.py` — gesture detection utilities
- `actions.py` — OS actions (keyboard/mouse)
- `hud.py` — on-screen overlay
- `utils.py` — smoothing, geometry
