import numpy as np
import tensorflow as tf
import gradio as gr

from PIL import Image
from pathlib import Path

# Load the trained MNIST CNN model
MODEL_PATH = Path(__file__).parent / "mnist_cnn.keras"
model = tf.keras.models.load_model(MODEL_PATH)


def predict_digit(image):

    # Check for empty input
    if image is None:
        return "Invalid input: Please upload an image.", ""

    try:
        # Convert image to grayscale
        image = image.convert("L")

        # Resize image to MNIST dimensions
        image = image.resize((28, 28))

        # Convert image into NumPy array
        image_array = np.array(image).astype("float32")

        # Check for blank image
        if np.std(image_array) < 8:
            return "Invalid input: Blank image. Please upload a digit.", ""

        # Invert image if background is brighter
        if np.mean(image_array) > 127:
            image_array = 255 - image_array

        # Normalize pixel values
        image_array = image_array / 255.0

        # Reshape for CNN input
        image_array = image_array.reshape(1, 28, 28, 1)

        # Predict digit
        prediction = model.predict(image_array, verbose=0)

        predicted_digit = int(np.argmax(prediction[0]))
        confidence = float(np.max(prediction[0])) * 100

        return (
            f"Predicted Digit: {predicted_digit}",
            f"Confidence: {confidence:.2f}%"
        )

    except Exception:
        return (
            "Unable to process image. Please upload a valid image.",
            ""
        )


# Create Gradio interface
demo = gr.Interface(
    fn=predict_digit,

    inputs=gr.Image(
        type="pil",
        label="Upload a handwritten digit image"
    ),

    outputs=[
        gr.Textbox(label="Prediction"),
        gr.Textbox(label="Confidence")
    ],

    title="MNIST Handwritten Digit Recognition",

    description=(
        "Upload an image containing one handwritten digit "
        "from 0 to 9. The CNN model predicts the digit."
    )
)


if __name__ == "__main__":
    demo.launch(share=True)
