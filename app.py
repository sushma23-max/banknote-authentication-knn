
import streamlit as st
import numpy as np
import joblib
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).parent

# Load trained model and scaler
model = joblib.load(PROJECT_DIR / "banknote_knn_model.pkl")
scaler = joblib.load(PROJECT_DIR / "banknote_scaler.pkl")

# Page configuration
st.set_page_config(
    page_title="Banknote Authentication",
    page_icon="💵",
    layout="centered"
)

st.title("💵 Banknote Authentication System")
st.write("KNN Machine Learning Prediction Application")

st.markdown("---")

st.subheader("Enter Banknote Features")

variance = st.number_input("Variance", value=0.0)
skewness = st.number_input("Skewness", value=0.0)
curtosis = st.number_input("Curtosis", value=0.0)
entropy = st.number_input("Entropy", value=0.0)

if st.button("Predict Banknote"):

    input_data = np.array([[
        variance,
        skewness,
        curtosis,
        entropy
    ]])

    scaled_data = scaler.transform(input_data)

    prediction = model.predict(scaled_data)[0]

    st.markdown("---")

    if prediction == 0:
        st.success("Prediction: Genuine Banknote")
    else:
        st.error("Prediction: Forged Banknote")

st.markdown("---")
st.caption("Banknote Authentication | KNN Classification")
