from sklearn.neighbors import NearestNeighbors
from typing import Dict, List
import numpy as np

class RecommendationModel:
    def __init__(self):
        self.model = NearestNeighbors(n_neighbors=5, metric='cosine')
        self.feature_names = [
            "user_age",
            "user_transaction_count",
            "user_avg_transaction_amount",
        ]
    
    def train(self, X: np.ndarray):
        self.model.fit(X)
    
    def predict(self, features: Dict) -> List[int]:
        X = np.array([[features[name] for name in self.feature_names]])
        distances, indices = self.model.kneighbors(X)
        return indices[0].tolist()
