import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from models.fraud_detection.train import train_fraud_model
from models.recommendation.train import train_recommendation_model
from models.forecasting.train import train_forecasting_model

def train_all_models():
    print("Training fraud detection model...")
    train_fraud_model()
    
    print("Training recommendation model...")
    train_recommendation_model()
    
    print("Training forecasting model...")
    train_forecasting_model()
    
    print("All models trained successfully")

if __name__ == "__main__":
    train_all_models()
