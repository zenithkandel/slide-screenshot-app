# Automatic Slide Screenshot App 📸

A Python application that automatically captures screenshots whenever slides change during online meetings (Teams, Zoom, etc.).

## Features ✨

- **Automatic Detection**: Uses image comparison to detect when slides change
- **Smart Capturing**: Only saves screenshots when content actually changes
- **Easy to Use**: Simple menu-driven interface
- **Configurable**: Adjust sensitivity and check intervals
- **Lightweight**: Minimal system resources usage

## Quick Start 🚀

1. **Run the app:**
   ```bash
   python main.py
   ```

2. **Choose option 1** to start monitoring slides

3. **Press 'q'** to stop monitoring or **Ctrl+C** to exit

## How It Works 🔧

1. Takes screenshots at regular intervals (every 3 seconds by default)
2. Compares each new screenshot with the previous one
3. If the similarity is below the threshold (meaning content changed), saves the screenshot
4. Continues monitoring until you stop it

## Configuration ⚙️

You can adjust these settings in `main.py`:

- `CHECK_INTERVAL`: Seconds between screenshot checks (default: 3)
- `SIMILARITY_THRESHOLD`: Sensitivity for detecting changes (default: 0.92)
  - Higher values (0.95-0.99) = More sensitive to small changes
  - Lower values (0.80-0.90) = Only detects major changes

## File Structure 📁

```
slide-screenshot-app/
├── main.py                 # Main application
├── screenshot_capture.py   # Screenshot and comparison logic
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── screenshots/           # Saved screenshots (created automatically)
```

## Tips for Use 💡

- **Test first**: Use option 2 to take a test screenshot and verify it works
- **Adjust sensitivity**: If it captures too many/few screenshots, modify `SIMILARITY_THRESHOLD`
- **Full screen Teams**: Works best when Teams is in full screen presentation mode
- **Multiple monitors**: Captures the entire screen, so position Teams on your main monitor

## Troubleshooting 🔧

**App not detecting changes?**
- Lower the similarity threshold (try 0.85-0.90)
- Make sure Teams is visible on screen

**Too many screenshots?**
- Increase the similarity threshold (try 0.95-0.98)
- Increase the check interval

**Permission errors?**
- Run as administrator if needed
- Make sure the screenshots folder is writable

## Requirements 📋

- Python 3.7+
- pillow (for screenshots)
- opencv-python (for image comparison)
- numpy (for image processing)
- keyboard (for hotkeys)

## Usage During Meeting 👨‍💻

1. Start your Teams meeting
2. Run the app and choose option 1
3. Switch to Teams and begin presentation
4. The app will automatically capture screenshots when slides change
5. Press 'q' when the presentation is over
6. Find your screenshots in the `screenshots/` folder

Perfect for automatically documenting presentations without manual intervention! 🎯
<!-- streak-auto:2026-04-05T09:24:01 -->
