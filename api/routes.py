from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, List
import joblib
from pathlib import Path
from serving.ab_testing.traffic_splitter import TrafficSplitter
from monitoring.metrics import track_prediction

router = APIRouter()
traffic_splitter = TrafficSplitter(split_ratio=0.5)

fraud_model = joblib.load(Path("models/fraud_detection/fraud_model.pkl"))
recommendation_model = joblib.load(Path("models/recommendation/recommendation_model.pkl"))
forecasting_model = joblib.load(Path("models/forecasting/forecasting_model.pkl"))

class PredictionRequest(BaseModel):
    user_id: int
    features: Dict

class PredictionResponse(BaseModel):
    prediction: float
    model: str
    version: str

@router.post("/predict/fraud", response_model=PredictionResponse)
@track_prediction("fraud_detection")
async def predict_fraud(request: PredictionRequest):
    version = traffic_splitter.route_request(request.user_id)
    prediction = fraud_model.predict(request.features)
    return PredictionResponse(
        prediction=prediction,
        model="fraud_detection",
        version=version
    )

@router.post("/predict/recommend")
@track_prediction("recommendation")
async def predict_recommendations(request: PredictionRequest):
    version = traffic_splitter.route_request(request.user_id)
    recommendations = recommendation_model.predict(request.features)
    return {
        "recommendations": recommendations,
        "model": "recommendation",
        "version": version
    }

@router.post("/predict/forecast", response_model=PredictionResponse)
@track_prediction("forecasting")
async def predict_forecast(request: PredictionRequest):
    version = traffic_splitter.route_request(request.user_id)
    prediction = forecasting_model.predict(request.features)
    return PredictionResponse(
        prediction=prediction,
        model="forecasting",
        version=version
    )

@router.get("/ab-test/stats")
async def get_ab_test_stats():
    return traffic_splitter.get_stats()

@router.get("/health")
async def health():
    return {"status": "healthy"}
