# CLAUDE.md — Study-01 (Handwritten Digit Recognition)

## Project Overview
A handwritten digit (0–9) recognizer trained on the MNIST dataset.
The project is split into two versions that share the same model idea:
- `desktop_version/` — Tkinter desktop app (draw with the mouse, click Recognize)
- `web_version/` — Flask web app (draw on an HTML canvas in the browser)

## Commands
- Install: `pip install -r requirements.txt`
- Desktop: `python desktop_version/digit_recognition.py` or double-click `run_digit_recognition.bat`
- Web: `python web_version/app.py` then open http://localhost:5000

## Tech Stack
Python 3.10+, TensorFlow/Keras (CNN), NumPy, Pillow, Tkinter, Flask

## Architecture
- The first run trains a small CNN on MNIST (≈1–2 min on CPU) and saves `mnist_cnn.keras`.
- Later runs load the saved model instead of retraining.
- Drawn images are converted to 28×28 grayscale, centered by bounding box, and normalized like MNIST.

## Code Style
- All code and comments are written in English.
- Every file starts with a header comment containing the creation date and time.

## Development Notes
- Keep folder and file names in English only (Korean paths can cause encoding errors on Windows).
- Version-specific rules live in each sub-folder's CLAUDE.md.
