# CLAUDE.md — web_version

- Backend: Flask (`app.py`), single endpoint `POST /predict` that accepts a base64 PNG.
- Frontend: `templates/index.html`, plain HTML/CSS/JS with a 280×280 `<canvas>`.
- Support both mouse and touch drawing.
- Show the predicted digit, confidence, and a bar chart of all 10 probabilities.
- Model file: `mnist_cnn.keras` in this folder; train automatically if missing.
- Run with `python app.py` and open http://localhost:5000.
