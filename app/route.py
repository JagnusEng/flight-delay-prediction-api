from fastapi import APIRouter
from app.schemas import FlightDelayRequest
from app.routes.predict import predict_delay

router = APIRouter()


#When someone sends a Post req to /predict run this function
@router.post("/predict")
def predict(request: FlightDelayRequest):
    result = predict_delay(request)
    return result