Scratch Image Classifier – AI Quality Control Project

🔹 Project Type: Computer Vision / Deep Learning
🔹 Tools & Frameworks: Python, TensorFlow/Keras, OpenCV, Streamlit, Google Colab
🔹 Skills Demonstrated: CNN Design, Model Training & Fine-Tuning, Data Preprocessing, Deployment

Project Overview

The Scratch Image Classifier is an AI-based system designed to automatically detect product quality by classifying images as Good or Scratched. The solution automates quality control, reduces manual inspection, and improves accuracy and efficiency.


Key Features

Image Classification: Automatically detects scratches on products using deep learning.

High Accuracy: Achieves ~92% accuracy with fine-tuned CNN models.

Real-Time Deployment: Integrated with a Streamlit web application for instant predictions.

Data Augmentation & Preprocessing: Handles image resizing, normalization, and augmentation for robust model training.

Technical Details


1. Dataset:

Images of Good vs Scratched products

Preprocessing: Resize to 128x128 pixels, normalization, augmentation

Split: 80% training, 20% testing


2. Model Architecture:

Convolutional Neural Network (CNN)

Input → Conv + Pool → Flatten → Dense → Output (Softmax)

Fine-Tuning applied to improve model generalization


3. Training & Evaluation:

Optimizer: Adam

Loss: Categorical Crossentropy

Epochs: 20–30

Accuracy: ~92%

Fine-Tuned model for better performance


4. Deployment:

Streamlit web app for real-time predictions

User uploads image → preprocessing → model prediction → result displayed

Step-by-Step Workflow

Mount Google Drive and load dataset

Extract and organize images into Good/Scratched folders

Visualize and analyze data

Preprocess and augment images

Train CNN model and fine-tune selected layers

Evaluate model performance

Deploy model using Streamlit for real-time inference

Outcome & Future Work

Fully functional classifier for automated quality control

Streamlit app supports real-time usage

High reliability in distinguishing Good vs Scratched images


Future Improvements:

Expand dataset to include more defect types

Use transfer learning for faster training and higher accuracy

Multi-class defect classification


Tools & Technologies

Programming Languages: Python

Deep Learning: TensorFlow/Keras, CNN

Image Processing: OpenCV, PIL

Web Deployment: Streamlit

Data Handling: Pandas, NumPy

Environment: Google Colab
