# Import required libraries
import pandas as pd

# Preprocessing function
def preprocess_data(df):

    # Fill missing values in total_bedrooms with median
    df['total_bedrooms'].fillna(df['total_bedrooms'].median(), inplace=True)

    # Convert categorical column to numeric using one-hot encoding
    df = pd.get_dummies(df, columns=['ocean_proximity'])

    return df