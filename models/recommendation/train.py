import pandas as pd
import joblib
from pathlib import Path
from .model import RecommendationModel
import mlflow

def train_recommendation_model():
    mlflow.set_experiment("recommendation")
    
    df = pd.read_parquet("feast/data/sample_data.parquet")
    
    feature_cols = [
        "user_age",
        "user_transaction_count",
        "user_avg_transaction_amount",
    ]
    
    X = df[feature_cols].values
    
    with mlflow.start_run():
        model = RecommendationModel()
        model.train(X)
        
        mlflow.log_param("n_neighbors", 5)
        mlflow.log_param("model_type", "NearestNeighbors")
        
        output_path = Path("models/recommendation/recommendation_model.pkl")
        joblib.dump(model, output_path)
        
        print(f"Model saved to {output_path}")

if __name__ == "__main__":
    train_recommendation_model()
