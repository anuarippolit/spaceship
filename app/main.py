from fastapi import FastAPI, HTTPException, status
from app.schemas import PassengerData, PredictionResponse, HealthResponse
from app.services import model_service

app = FastAPI(
    title="Spaceship Titanic Prediction API",
    version="1.0.0"
)

@app.get("/healthz/liveness", status_code=status.HTTP_200_OK)
def liveness():
    return {"status": "alive"}

@app.get("/healthz/readiness", response_model=HealthResponse)
def readiness():
    is_loaded = model_service.model is not None
    if not is_loaded:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model is not loaded"
        )
    return HealthResponse(status="ready", model_loaded=True)

@app.post("/predict", response_model=PredictionResponse)
def predict(passenger: PassengerData):
    if model_service.model is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail="Model artifact is not loaded."
        )

    pred, prob = model_service.predict(passenger.model_dump())

    return PredictionResponse(
        PassengerId=passenger.PassengerId,
        Transported=pred,
        Probability=prob
    )