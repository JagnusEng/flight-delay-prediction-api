"""

API request
    ↓
route (FastAPI)
    ↓
predict service
    ↓
model_loader (already loaded)
    ↓
model.predict()
    ↓
response
----

Loading the trained ML model
Loading supporting tools (scaler, features)
Making them available to the rest of the app
"""


import joblib

def load_artifacts():
    try:
        #load trained model
        model = joblib.load("artifacts/model.pkl")

        # Load scaler used during training
        scaler = joblib.load("artifacts/scaler.pkl")

        # Load the list of the trained columns
        # Helps align inference input to match trained input
        feature_columns = joblib.load("artifacts/feature_columns.pkl")

        return model, scaler, feature_columns
    
    except FileNotFoundError as e:
        # Raise an error if files are missing
        raise RuntimeError(f"Missing artifacts file: {e}")
    
    except Exception as e:
        # Catch any other loading error
        raise RuntimeError(f"Error loading ML artifacts: {e}")
    

# Load artifacts once when this module is imported
# This means the API does not reload them for every request
model, scaler, feature_columns = load_artifacts()

