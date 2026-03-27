# Flight Delay Prediction API

## Overview

This project is a machine learning-powered REST API that predicts whether a flight will be delayed based on input features such as airline, route, departure time, and flight details.

The system demonstrates a complete end-to-end ML pipeline, including:

- Data preprocessing
- Feature engineering
- Model training
- Model serialization
- API deployment using FastAPI

## Features

- Input validation with Pydantic
- Predicts flight delay (0 = No Delay, 1 = Delay)
- ML inference using a trained model
- Preprocessing pipeline for API inputs
- Probability output
- Health check endpoint
- Unit tests

## Tech Stack

- Python
- FastAPI
- scikit-learn
- pandas
- joblib
- Uvicorn

## API Endpoints

- GET /
- GET /health
- POST /predict

## Project Architecture

Client → FastAPI route → schema validation → preprocessing → scaler → model → JSON response

## API Endpoint - POST/predict

{
"airline": "AA",
"origin": "JFK",
"destination": "MIA",
"scheduled_departure_time": "14:30",
"distance": 1090,
"month": 3,
"day_of_month": 27,
"day_of_week": 5,
"cancelled": 0,
"diverted": 0,
"scheduled_elapsed_time": 180
}

## Response Example

{
"prediction": 1,
"delay_probability": 0.97
}

## Model Pipeline

- Raw Dataset  
  ↓
- Data Cleaning  
  ↓
- Feature Engineering  
  ↓
- Train/Test Split  
  ↓
- Model Training (Logistic Regression)  
  ↓
- Model Evaluation  
  ↓
- Save Artifacts (model, scaler, feature columns)

## Prediction Pipeline

- API Input
  ↓
- Validation
  ↓
- Convert to DataFrame
  ↓
- One-hot encoding
  ↓
- Align feature columns
  ↓
- Scale features
  ↓
- Predict
  ↓
- Return JSON response

## Observations & Limitations

During testing, the following behaviors were observed:

- Model predictions tend to be highly confident (~0.8–0.98)
- Changes in certain features (e.g., departure time, airline) had limited impact on predictions
- This suggests potential issues with:
- Feature engineering consistency between training and inference
- Feature importance imbalance
- Model calibration

## Future Improvements

- Docker support
- deployment
- logging
- model monitoring

## Project Structure

This project follows a modular architecture:

- **app/** → API logic and routes
- **services/** → ML pipeline and prediction logic
- **artifacts/** → trained model and preprocessing objects
- **notebooks/** → model training and experimentation
- **test/** → API testing

Flight_Delay_API/
│
├── app/
│ ├── main.py
│ ├── route.py
│ ├── routes/
│ │ └── predict.py
│ ├── schemas.py
│ ├── services/
│ │ ├── model_loader.py
│ │ ├── predictor.py
│ │ └── preprocessing.py
│
├── artifacts/
│ ├── model.pkl
│ ├── scaler.pkl
│ ├── feature_columns.pkl
│
├── notebooks/
│ └── FlightDelay.ipynb
│
├── test/
│ └── test_api.py
│
├── requirements.txt
└── README.md
