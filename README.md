# California Housing Price Prediction 

## Project Overview
This project predicts housing prices in California using a Machine Learning model.

## Technologies Used
- Python
- Scikit-learn
- FastAPI
- Streamlit
- Pandas
- Matplotlib

##  Project Structure
```
│
├── backend
│ ├── app.py
│ ├── predict.py
│ ├── preprocess.py
│ ├── train_model.py
│ ├── visualize.py
│
├── frontend
│ ├── index.html
│ ├── streamlit_app.py
│ ├── prediction_chart.png
│
├── datasets
│ ├── housing.csv
│
├── models
│ ├── model.pkl
│
├── requirements.txt
└── README.md
```
##  How to Run the Project

### 1. Install dependencies
```bash
pip install -r requirements.txt
```
### 2. Run FastAPI backend
uvicorn backend.app:app --reload
### 3. Run Streamlit frontend
streamlit run frontend/streamlit_app.py
### 4. Open in browser
http://localhost:8501
# Features
1-Upload CSV file
2-Predict housing prices
3-Display results
4-Show prediction chart

## Author
Nada Nejmat