# Created: 2026-12-08 07:00 (KST)
# Handwritten digit recognition - desktop version (Tkinter + Keras CNN trained on MNIST).
"""Draw a digit (0-9) with the mouse and click Recognize to see the prediction."""

from __future__ import annotations

import os

try:  # Tkinter is only needed for the desktop GUI; the web version imports this module too.
    import tkinter as tk
    from tkinter import messagebox
except ImportError:  # pragma: no cover
    tk = None

import numpy as np
from PIL import Image, ImageDraw, ImageOps

MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mnist_cnn.keras")
CANVAS_SIZE = 280
BRUSH_RADIUS = 10


def build_and_train_model():
    """Train a small CNN on MNIST and save it. Takes about 1-2 minutes on a CPU."""
    import tensorflow as tf

    print("No saved model found. Training a CNN on MNIST (first run only)...")
    (x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
    x_train = x_train[..., np.newaxis].astype("float32") / 255.0
    x_test = x_test[..., np.newaxis].astype("float32") / 255.0

    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(28, 28, 1)),
        tf.keras.layers.Conv2D(32, 3, activation="relu"),
        tf.keras.layers.MaxPooling2D(),
        tf.keras.layers.Conv2D(64, 3, activation="relu"),
        tf.keras.layers.MaxPooling2D(),
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(128, activation="relu"),
        tf.keras.layers.Dense(10, activation="softmax"),
    ])
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    model.fit(x_train, y_train, epochs=3, batch_size=128, validation_split=0.1, verbose=2)
    _, accuracy = model.evaluate(x_test, y_test, verbose=0)
    print(f"Test accuracy: {accuracy:.4f}")
    model.save(MODEL_PATH)
    return model


def load_model():
    """Load the saved model, or train a new one if it does not exist yet."""
    import tensorflow as tf

    if os.path.exists(MODEL_PATH):
        return tf.keras.models.load_model(MODEL_PATH)
    return build_and_train_model()


def preprocess(image: Image.Image) -> np.ndarray:
    """Convert a white-background drawing into an MNIST-style 28x28 array."""
    gray = ImageOps.invert(image.convert("L"))          # MNIST uses white digits on black
    bbox = gray.getbbox()
    if bbox is None:
        return None
    digit = gray.crop(bbox)
    # Fit the digit into a 20x20 box while keeping the aspect ratio (same as MNIST).
    w, h = digit.size
    scale = 20.0 / max(w, h)
    digit = digit.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.LANCZOS)
    canvas = Image.new("L", (28, 28), 0)
    canvas.paste(digit, ((28 - digit.size[0]) // 2, (28 - digit.size[1]) // 2))
    # Shift by center of mass so the digit sits where MNIST digits sit.
    arr = np.asarray(canvas, dtype="float32") / 255.0
    total = arr.sum()
    if total > 0:
        ys, xs = np.indices(arr.shape)
        cy, cx = (ys * arr).sum() / total, (xs * arr).sum() / total
        arr = np.roll(arr, (int(round(14 - cy)), int(round(14 - cx))), axis=(0, 1))
    return arr.reshape(1, 28, 28, 1)


class DigitApp:
    def __init__(self, root: tk.Tk, model):
        self.model = model
        self.root = root
        root.title("Handwritten Digit Recognizer")
        root.resizable(False, False)

        tk.Label(root, text="Draw a digit (0-9) below", font=("Segoe UI", 13)).pack(pady=(12, 6))
        self.canvas = tk.Canvas(root, width=CANVAS_SIZE, height=CANVAS_SIZE, bg="white",
                                cursor="cross", highlightthickness=2, highlightbackground="#888")
        self.canvas.pack(padx=16)
        self.canvas.bind("<B1-Motion>", self.draw)
        self.canvas.bind("<Button-1>", self.draw)

        # Off-screen PIL image that mirrors the canvas for prediction.
        self.image = Image.new("RGB", (CANVAS_SIZE, CANVAS_SIZE), "white")
        self.pen = ImageDraw.Draw(self.image)

        buttons = tk.Frame(root)
        buttons.pack(pady=10)
        tk.Button(buttons, text="Clear", width=12, command=self.clear).pack(side="left", padx=6)
        tk.Button(buttons, text="Recognize", width=12, bg="#4285f4", fg="white",
                  command=self.recognize).pack(side="left", padx=6)

        self.result = tk.Label(root, text="Result: -", font=("Segoe UI", 22, "bold"))
        self.result.pack()
        self.detail = tk.Label(root, text="", font=("Segoe UI", 10), fg="#555")
        self.detail.pack(pady=(0, 14))

    def draw(self, event):
        r = BRUSH_RADIUS
        self.canvas.create_oval(event.x - r, event.y - r, event.x + r, event.y + r, fill="black", outline="black")
        self.pen.ellipse([event.x - r, event.y - r, event.x + r, event.y + r], fill="black")

    def clear(self):
        self.canvas.delete("all")
        self.pen.rectangle([0, 0, CANVAS_SIZE, CANVAS_SIZE], fill="white")
        self.result.config(text="Result: -")
        self.detail.config(text="")

    def recognize(self):
        x = preprocess(self.image)
        if x is None:
            messagebox.showinfo("Empty canvas", "Please draw a digit first.")
            return
        probs = self.model.predict(x, verbose=0)[0]
        digit = int(np.argmax(probs))
        self.result.config(text=f"Result: {digit}")
        top3 = np.argsort(probs)[::-1][:3]
        self.detail.config(text="Confidence: " + "  ".join(f"{d}={probs[d] * 100:.1f}%" for d in top3))


def main():
    model = load_model()
    root = tk.Tk()
    DigitApp(root, model)
    root.mainloop()


if __name__ == "__main__":
    main()
