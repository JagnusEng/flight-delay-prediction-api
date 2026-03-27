from fastapi import HTTPException

from app.schemas import FlightDelayRequest
from app.services.model_loader import model, scaler
from app.services.preprocessing import prepare_input

def predict_delay(request: FlightDelayRequest) -> dict:
    """
    Run the full prediction pipeline.

    Steps:
    1. Prepare input
    2. Scale input
    3. Predict class
    4. Predict probability
    5. Return clean JSON-ready result
    """

    try:
        # Turn the incoming request into model-ready DataFrame
        df = prepare_input(request)

        # Apply the same scaler used during training
        scaled_data = scaler.transform(df)

        # Predict the class (for wxample 0 = not delayed, 1 = delayed)
        prediction = model.predict(scaled_data)[0]

        # Predict class probability if supported
        if hasattr(model, "predict_proba"):
            probability = model.predict_proba(scaled_data)[0][1]
        else:
            # Some models do not support probabilities
            probability = None

        return {
            "prediction": int(prediction),
            "delay_probability": float(probability) if probability is not None else 0.0
        }
    
    except HTTPException:
        # Re-raise FastAPI HTTP errors unchanged
        raise

    except Exception as e:
        #Return a controlled server error instead of cashing with a messy traceback
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )
