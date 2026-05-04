# Import required libraries
import pandas as pd
import joblib
import os
from sklearn.linear_model import LinearRegression

# Get project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "datasets", "housing.csv")
MODEL_PATH = os.path.join(BASE_DIR, "models", "model.pkl")

# Load dataset
df = pd.read_csv(DATA_PATH)

# Fill missing values
df['total_bedrooms'].fillna(df['total_bedrooms'].median(), inplace=True)

# Convert categorical column to numeric
df = pd.get_dummies(df, columns=['ocean_proximity'])

# Separate features and target
X = df.drop('median_house_value', axis=1)
y = df['median_house_value']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, MODEL_PATH)

print("Model trained and saved successfully!")