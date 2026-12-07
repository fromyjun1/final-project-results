# Created: 2026-12-08 07:00 (KST)
# Handwritten digit recognition - web version (Flask + Keras CNN trained on MNIST).
"""Run `python app.py` and open http://localhost:5000 in a browser."""

import base64
import io
import os
import sys

import numpy as np
from flask import Flask, jsonify, render_template, request
from PIL import Image

# Reuse the training and preprocessing code from the desktop version.
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "desktop_version"))
import digit_recognition as core  # noqa: E402

# Keep the web model file inside this folder.
core.MODEL_PATH = os.path.join(HERE, "mnist_cnn.keras")

app = Flask(__name__)
model = core.load_model()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}
    image_data = data.get("image", "")
    if "," in image_data:
        image_data = image_data.split(",", 1)[1]
    try:
        image = Image.open(io.BytesIO(base64.b64decode(image_data)))
        # Flatten transparency onto a white background.
        background = Image.new("RGB", image.size, "white")
        background.paste(image, mask=image.convert("RGBA").split()[-1])
    except Exception:
        return jsonify(error="Invalid image data."), 400

    x = core.preprocess(background)
    if x is None:
        return jsonify(error="The canvas is empty. Please draw a digit."), 400

    probs = model.predict(x, verbose=0)[0]
    digit = int(np.argmax(probs))
    return jsonify(digit=digit, confidence=float(probs[digit]),
                   probabilities=[float(p) for p in probs])


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
