from sklearn.ensemble import RandomForestClassifier
from typing import Dict, List
import numpy as np

class FraudDetectionModel:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.feature_names = [
            "user_transaction_count",
            "user_avg_transaction_amount",
            "transaction_amount",
            "transaction_distance_from_home",
        ]
    
    def train(self, X: np.ndarray, y: np.ndarray):
        self.model.fit(X, y)
    
    def predict(self, features: Dict) -> float:
        X = np.array([[features[name] for name in self.feature_names]])
        return self.model.predict_proba(X)[0][1]
