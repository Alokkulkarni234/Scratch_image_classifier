import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# -------------------------------
# Load the Saved Model
# -------------------------------
MODEL_PATH = "C:\Users\Alok\Downloads\scratch_model\scratch_model\scratch_detector_tf.keras"   # put model in same folder as app.py

@st.cache_resource
def load_model():
    model = tf.keras.models.load_model(MODEL_PATH)
    return model

model = load_model()

# -------------------------------
# Prediction Function
# -------------------------------
def predict_image(image):
    img = image.resize((224, 224))
    img_array = tf.keras.preprocessing.image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0

    pred = model.predict(img_array, verbose=0)[0][0]
    label = "SCRATCHED" if pred >= 0.5 else "GOOD"
    confidence = float(pred)

    return label, confidence


# -------------------------------
# Streamlit UI
# -------------------------------
st.title("🔍 Scratch Detection App")
st.write("Upload an image and the model will classify it as **GOOD** or **SCRATCHED**.")

uploaded_files = st.file_uploader(
    "Upload Images", 
    type=["jpg", "jpeg", "png"], 
    accept_multiple_files=True
)

if uploaded_files:
    for file in uploaded_files:
        st.write("---")
        st.image(file, caption="Uploaded Image", use_column_width=True)

        image = Image.open(file).convert("RGB")
        label, confidence = predict_image(image)

        st.subheader(f"Prediction: **{label}**")
        st.write(f"Confidence Score: `{confidence:.3f}`")

