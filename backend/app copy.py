# Import libraries
from fastapi import FastAPI, UploadFile, File
import pandas as pd
import io

# Import our functions
from preprocess import preprocess_data
from predict import predict_data

# Create FastAPI app
app = FastAPI()

# API endpoint
@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    # Read uploaded CSV file
    contents = await file.read()
    df = pd.read_csv(io.StringIO(contents.decode("utf-8")))

    # Preprocess data
    df_processed = preprocess_data(df)

    # Make predictions
    predictions = predict_data(df_processed)

    # Return predictions as list
    return {"predictions": predictions.tolist()}