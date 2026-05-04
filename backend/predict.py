# Import required libraries
import joblib
import os

# Get model path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "model.pkl")

# Load trained model
model = joblib.load(MODEL_PATH)

# Prediction function
def predict_data(df):

    # Match input columns with model training columns
    df = df.reindex(columns=model.feature_names_in_, fill_value=0)

    # Make predictions
    predictions = model.predict(df)

    return predictions