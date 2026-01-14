from sklearn.linear_model import LinearRegression
from typing import Dict
import numpy as np

class ForecastingModel:
    def __init__(self):
        self.model = LinearRegression()
        self.feature_names = [
            "transaction_hour",
            "transaction_day_of_week",
            "user_avg_transaction_amount",
        ]
    
    def train(self, X: np.ndarray, y: np.ndarray):
        self.model.fit(X, y)
    
    def predict(self, features: Dict) -> float:
        X = np.array([[features[name] for name in self.feature_names]])
        return float(self.model.predict(X)[0])
