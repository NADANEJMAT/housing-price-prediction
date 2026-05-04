# Import required libraries
import streamlit as st
import requests
import pandas as pd

# App title
st.title("California Housing Price Prediction")

# App description
st.write("Upload a CSV file to predict housing prices using the trained ML model.")

# Upload CSV file
uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

# Predict button
if st.button("Predict"):

    # Check if file is uploaded
    if uploaded_file is not None:

        # Send file to FastAPI
        files = {"file": uploaded_file.getvalue()}
        response = requests.post("http://127.0.0.1:8000/predict", files=files)

        # Check API response
        if response.status_code == 200:
            data = response.json()

            # Show first 10 predictions
            predictions = data["predictions"]
            st.subheader("First 10 Predictions")
            st.write(predictions[:10])

            # Show chart
            st.subheader("Prediction Chart")
            st.image("frontend/prediction_chart.png")

        else:
            st.error("Error: API request failed.")

    else:
        st.warning("Please upload a CSV file first.")