import pandas as pd
import joblib
from pathlib import Path
from .model import FraudDetectionModel
import mlflow
import mlflow.sklearn

def train_fraud_model():
    mlflow.set_experiment("fraud_detection")
    
    df = pd.read_parquet("feast/data/sample_data.parquet")
    
    feature_cols = [
        "user_transaction_count",
        "user_avg_transaction_amount",
        "transaction_amount",
        "transaction_distance_from_home",
    ]
    
    X = df[feature_cols].values
    y = df["is_fraud"].values
    
    with mlflow.start_run():
        model = FraudDetectionModel()
        model.train(X, y)
        
        mlflow.log_param("n_estimators", 100)
        mlflow.log_param("model_type", "RandomForest")
        
        output_path = Path("models/fraud_detection/fraud_model.pkl")
        joblib.dump(model, output_path)
        
        mlflow.sklearn.log_model(model.model, "model")
        print(f"Model saved to {output_path}")

if __name__ == "__main__":
    train_fraud_model()
