# Import libraries
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import io

# Import our functions
from backend.preprocess import preprocess_data
from backend.predict import predict_data
from backend.visualize import create_chart

# Create FastAPI app
app = FastAPI()

# Enable CORS (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # allow all origins
    allow_credentials=False,   # IMPORTANT: must be False
    allow_methods=["*"],
    allow_headers=["*"],
)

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

    # Create chart
    chart_path = create_chart(predictions)

    # Return results
    return {
        "predictions": predictions.tolist(),
        "chart": chart_path
    }