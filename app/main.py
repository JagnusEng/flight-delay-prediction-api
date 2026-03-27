"""
API title
version
description
separate router imports
healthier structure
"""


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

#Import the prediction router from the routes folder
from app.routes.predict import router as predict_router

#Create the FastAPI app with metadata
#This makes Swagger docs look more professional
app = FastAPI(
    title = "Flight Delay Prediction API",
    description = "An AI/ML API that predicts whether a flight is likely to be delayed.",
    version = "2.0.0"
)


# CORS allows frontend apps or other clients to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Basic root so users know the API is running
@app.get("/")
def read_root():
    return {
        "message": "Flight Delay Prediction API is running"
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }


#Include all prediction-related routes
app.include_router(predict_router)


