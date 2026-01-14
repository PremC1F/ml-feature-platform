from ray import serve
import joblib
from pathlib import Path
from typing import Dict
import logging

logger = logging.getLogger(__name__)

@serve.deployment(num_replicas=2)
class FraudDetectionDeployment:
    def __init__(self):
        model_path = Path("models/fraud_detection/fraud_model.pkl")
        self.model = joblib.load(model_path)
        logger.info("Fraud detection model loaded")
    
    async def __call__(self, request: Dict) -> Dict:
        features = await request.json()
        prediction = self.model.predict(features)
        return {"fraud_probability": prediction, "model": "fraud_detection"}

@serve.deployment(num_replicas=2)
class RecommendationDeployment:
    def __init__(self):
        model_path = Path("models/recommendation/recommendation_model.pkl")
        self.model = joblib.load(model_path)
        logger.info("Recommendation model loaded")
    
    async def __call__(self, request: Dict) -> Dict:
        features = await request.json()
        predictions = self.model.predict(features)
        return {"recommendations": predictions, "model": "recommendation"}

@serve.deployment(num_replicas=2)
class ForecastingDeployment:
    def __init__(self):
        model_path = Path("models/forecasting/forecasting_model.pkl")
        self.model = joblib.load(model_path)
        logger.info("Forecasting model loaded")
    
    async def __call__(self, request: Dict) -> Dict:
        features = await request.json()
        prediction = self.model.predict(features)
        return {"forecast": prediction, "model": "forecasting"}
