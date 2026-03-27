"""
User sends JSON
        ↓
schema validates it
        ↓
prepare_input()
        ↓
convert to DataFrame
        ↓
encode text → numbers
        ↓
match training columns
        ↓
scale data
        ↓
model.predict()
        ↓
return result
"""

from fastapi import APIRouter

from app.schemas import FlightDelayRequest, FlightDelayResponse
from app.services.predictor import predict_delay

# Create a router object
router = APIRouter(tags=["Prediction"])


@router.post(
    "/predict",
    response_model=FlightDelayResponse,
    summary="Predict flight delay",
    description="Accepts flight details and returns a delay prediction and probability."
)
def predict(request: FlightDelayRequest):
    """
    API endpoint for flight delay prediction.

    The request body is validated by Pydantic before this function runs.
    """
    result = predict_delay(request)
    return result
    

















