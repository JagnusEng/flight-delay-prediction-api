"""
User JSON
   ↓
Validated request (schema)
   ↓
preprocessing.py
   ↓
Clean + transform + encode
   ↓
DataFrame ready for model

"""

import pandas as pd

from app.schemas import FlightDelayRequest
from app.services.model_loader import feature_columns


def convert_time_to_features(time_str: str) -> tuple[int, int, int]:
    """
    Convert 'HH:MM' into numeric features.

    Example:
        '14:30' -> hour=14, minute=30, total_minutes=870

    Why:
    Models cannot use raw clock strings directly very well.
    They need numeric features.
    """
    hour, minute = map(int, time_str.split(":"))
    total_minutes = hour * 60 + minute
    return hour, minute, total_minutes


def prepare_input(request: FlightDelayRequest) -> pd.DataFrame:
    """
    Convert one validated API request into a model-ready DataFrame.

    Steps:
    1. Convert request to dictionary
    2. Convert time string into numeric features
    3. Remove raw string time field
    4. Convert to DataFrame
    5. One-hot encode categorical columns
    6. Align columns with training feature list
    """

    # Convert the validated request object into a normal Python dictionary
    input_dict = request.model_dump()

    # Pull out the scheduled departure time string
    time_str = input_dict["scheduled_departure_time"]

    # Turn it into numeric features
    departure_hour, departure_minute, departure_total_minutes = convert_time_to_features(time_str)

    # Add the numeric time features back into the dictionary
    input_dict["departure_hour"] = departure_hour
    input_dict["departure_minute"] = departure_minute
    input_dict["departure_total_minutes"] = departure_total_minutes

    # Remove the raw time string because the model should use numeric values instead
    del input_dict["scheduled_departure_time"]

    # If flight_number is missing, replace it with 0 so the model still gets a numeric value
    if input_dict["flight_number"] is None:
        input_dict["flight_number"] = 0

    # Turn the dictionary into a one-row pandas DataFrame
    df = pd.DataFrame([input_dict])

    # Convert text columns like airline/origin/destination into model-friendly columns
    df = pd.get_dummies(df)

    # Align the DataFrame columns with the exact columns used during training
    # Missing columns get filled with 0
    df = df.reindex(columns=feature_columns, fill_value=0)

    return df