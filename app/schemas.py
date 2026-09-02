from pydantic import BaseModel, Field
from typing import Optional

class PassengerData(BaseModel):
    PassengerId: str = Field(..., example="0013_01")
    HomePlanet: Optional[str] = Field(None, example="Europa")
    CryoSleep: Optional[bool] = Field(None, example=True)
    Cabin: Optional[str] = Field(None, example="B/0/P")
    Destination: Optional[str] = Field(None, example="TRAPPIST-1e")
    Age: Optional[float] = Field(None, example=27.0)
    VIP: Optional[bool] = Field(None, example=False)
    RoomService: Optional[float] = Field(0.0, example=0.0)
    FoodCourt: Optional[float] = Field(0.0, example=0.0)
    ShoppingMall: Optional[float] = Field(0.0, example=0.0)
    Spa: Optional[float] = Field(0.0, example=0.0)
    VRDeck: Optional[float] = Field(0.0, example=0.0)
    Name: Optional[str] = Field(None, example="Nelis Henty")

class PredictionResponse(BaseModel):
    PassengerId: str
    Transported: bool
    Probability: float

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool