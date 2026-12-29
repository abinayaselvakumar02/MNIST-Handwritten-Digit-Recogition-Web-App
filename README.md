# MNIST Handwritten Digit Recognition Web App

A web application that uses a Convolutional Neural Network (CNN) to recognize handwritten digits from **0 to 9**. Upload an image containing one handwritten digit to receive a predicted digit and confidence score.

This project was completed as part of **Task 5: Deploy Your Model as a Web App with a Model Card**.

## Project Overview

This project demonstrates how to train a CNN using the MNIST handwritten digit dataset, save the trained model, and integrate it into a simple web application using Gradio.

## Features

- Upload an image containing one handwritten digit.
- Predict a digit from 0 to 9.
- Display the predicted digit and confidence score.
- Handle empty uploads and blank images with an informative message.
- Use a simple and interactive Gradio interface.

## Technologies Used

- Python
- TensorFlow and Keras
- NumPy
- Pillow (PIL)
- Gradio
- MNIST dataset

## Dataset

The model was trained and evaluated using the **MNIST handwritten digit dataset**.

- Training images: 60,000
- Test images: 10,000
- Image dimensions: 28 × 28 pixels
- Image format: Grayscale
- Number of classes: 10 (digits 0–9)

Uploaded images are converted to grayscale, resized to 28 × 28 pixels, and normalized before prediction.

## CNN Model Architecture

A Convolutional Neural Network (CNN) was used for handwritten digit classification.

The architecture contains:

1. Input layer for 28 × 28 grayscale images.
2. Convolutional layer with 32 filters and ReLU activation.
3. Max-pooling layer.
4. Convolutional layer with 64 filters and ReLU activation.
5. Max-pooling layer.
6. Flatten layer.
7. Dense layer with 128 neurons and ReLU activation.
8. Output layer with 10 neurons and softmax activation.

The model was compiled using the Adam optimizer and sparse categorical cross-entropy loss. It was trained for 5 epochs.

## Model Performance

The CNN model was evaluated using the MNIST test dataset.

| Evaluation Metric | Result |
|---|---:|
| Test Loss | 0.0362 |
| Test Accuracy | 98.8% |
| Training Epochs | 5 |

The model achieved **98.8% test accuracy** in the recorded evaluation.

## Run the Application Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd YOUR_REPOSITORY_FOLDER
```

Replace the placeholders with your actual GitHub repository URL and folder name.

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

On macOS or Linux:

```bash
source venv/bin/activate
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

Use a Python version supported by the TensorFlow version specified in your environment.

### 4. Check the project files

Make sure `app.py`, `mnist_cnn.keras`, and `requirements.txt` are in the repository's main folder.

### 5. Start the web application

```bash
python app.py
```

Gradio will display a local URL in the terminal. Open that URL in your browser to use the application.

## Application Screenshots

Create a folder named `screenshots` in the repository and add your actual screenshots using the exact filenames below.

### Valid Prediction

This screenshot should show a successfully uploaded handwritten digit and the model's prediction with its confidence score.

![Valid Prediction](screenshots/valid_prediction.png)

### Invalid Input

This screenshot should show the application's response when a blank image is uploaded.

![Invalid Input](screenshots/invalid_input.png)

## Model Card

### Model Details

- **Model name:** MNIST Handwritten Digit Recognition CNN
- **Model type:** Convolutional Neural Network (CNN)
- **Framework:** TensorFlow / Keras
- **Task:** Image classification
- **Input:** An image containing one handwritten digit
- **Output:** A predicted digit from 0 to 9 and a confidence score

### Intended Purpose

This model is intended for educational demonstrations and experimentation with handwritten digit recognition. It demonstrates how a trained deep-learning model can be integrated into a simple web application.

### Intended Users

- Students learning machine learning and deep learning.
- Developers experimenting with image classification.
- Users exploring a basic handwritten digit recognition application.

### Training Data

The model was trained and evaluated using the MNIST dataset, which contains grayscale images of handwritten digits from 0 to 9.

### Evaluation

The model achieved a test accuracy of **98.8%** and a test loss of **0.0362** on the MNIST test dataset in the recorded evaluation.

### Known Limitations

1. **Dataset limitation:** The model was trained on MNIST-style handwritten digits. It may not perform as well on handwriting styles that differ significantly from the training data.
2. **Image processing limitation:** Uploaded images are resized to 28 × 28 pixels. The application does not perform advanced digit cropping, centering, or alignment, which may affect predictions.
3. **Single-digit limitation:** The application is designed for one digit per image. It is not designed to recognize multiple digits, words, or complete documents.
4. **Confidence limitation:** The confidence score is the model's output probability. It is not a guarantee that the prediction is correct.
5. **Image quality limitation:** Unclear handwriting, unusual backgrounds, poor lighting, or low contrast may lead to incorrect predictions.

### Where the Model Should Not Be Used

- Medical, legal, financial, or other high-impact decision-making.
- Identity verification or biometric identification.
- Reading complete documents or recognizing multiple digits as a sequence.
- Situations where a guaranteed or error-free prediction is required.

### Ethical Considerations

This application should be used responsibly for learning and demonstration. Predictions may be incorrect and should be checked when accuracy matters. Avoid uploading private or sensitive images.

## Project Structure

After adding the notebook and both screenshots, the repository can be organized as follows:

```text
MNIST-Handwritten-Digit-Recognition/
│
├── app.py
├── mnist_cnn.keras
├── requirements.txt
├── README.md
├── MNIST_Handwritten_Digit_Web_App.ipynb
│
└── screenshots/
    ├── valid_prediction.png
    └── invalid_input.png
```

## Requirements

The `requirements.txt` file contains the Python packages required by the application. Install them with:

```bash
pip install -r requirements.txt
```

## Conclusion

This project demonstrates the process of training a CNN for handwritten digit recognition, evaluating its performance, saving the trained model, and integrating it into a Gradio web application. It also includes input validation, application screenshots, and a model card describing the model's purpose, performance, and limitations.
