#Defines what the user is allowed to send 

"""
Client sends JSON
      ↓
schemas.py checks it
      ↓
If good → route continues
If bad → FastAPI rejects it

"""

from pydantic import BaseModel, Field, field_validator

class FlightDelayRequest(BaseModel):
    # These are the fields the clients send into the API
    # the features the model use to predict delay
    airline: str = Field(..., example="AA")
    origin: str = Field(..., example="JFK")
    destination: str = Field(..., example="MIA")

    month: int = Field(..., ge=1, le=12, example=3)
    day_of_month: int = Field(..., ge=1, le=31, example=15)
    day_of_week: int = Field(..., ge=1, le=7, example=5)

    # The user sends time as a string like "14:30"
    scheduled_departure_time: str = Field(..., example="14:30")

    distance: float = Field(..., gt=0, example=1090)
    cancelled: bool = Field(..., example=False)
    diverted: bool = Field(..., example=False)
    scheduled_elapsed_time: float = Field(..., gt=0, example=180)

    # Optional means the user can send it or leave it out
    flight_number: int | None = Field(None, gt=0, example=245)


    @field_validator("scheduled_departure_time")
    @classmethod
    def validate_time(cls, value: str) -> str:
        #Split the string by colon
        parts = value.split(":")

        #Make sure it has exacly hour and minute
        if len(parts) != 2:
            raise ValueError("scheduled_departure_time must be in HH:MM format")

        hour, minute = parts

        if not hour.isdigit() or not minute.isdigit():
            raise ValueError("scheduled_departure_time must contain numbers only")

        hour = int(hour)
        minute = int(minute)

        if not (0 <= hour <= 23):
            raise ValueError("Hour must be between 00 and 23")

        if not (0 <= minute <= 59):
            raise ValueError("Minute must be between 00 and 59")

        return value
    

class FlightDelayResponse(BaseModel):
    #This defines exacly what the API returns to the user
    prediction: int = Field(..., example=1)
    delay_probability: float = Field(..., example=0.96)


      