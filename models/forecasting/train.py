import pandas as pd
import joblib
from pathlib import Path
from .model import ForecastingModel
import mlflow
import mlflow.sklearn

def train_forecasting_model():
    mlflow.set_experiment("forecasting")
    
    df = pd.read_parquet("feast/data/sample_data.parquet")
    
    feature_cols = [
        "transaction_hour",
        "transaction_day_of_week",
        "user_avg_transaction_amount",
    ]
    
    X = df[feature_cols].values
    y = df["transaction_amount"].values
    
    with mlflow.start_run():
        model = ForecastingModel()
        model.train(X, y)
        
        mlflow.log_param("model_type", "LinearRegression")
        
        output_path = Path("models/forecasting/forecasting_model.pkl")
        joblib.dump(model, output_path)
        
        mlflow.sklearn.log_model(model.model, "model")
        print(f"Model saved to {output_path}")

if __name__ == "__main__":
    train_forecasting_model()
