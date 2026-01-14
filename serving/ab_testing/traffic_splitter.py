import random
from typing import Dict, Callable
from enum import Enum

class ModelVersion(str, Enum):
    VERSION_A = "version_a"
    VERSION_B = "version_b"

class TrafficSplitter:
    def __init__(self, split_ratio: float = 0.5):
        self.split_ratio = split_ratio
        self.version_a_count = 0
        self.version_b_count = 0
    
    def route_request(self, user_id: int) -> ModelVersion:
        random.seed(user_id)
        
        if random.random() < self.split_ratio:
            self.version_a_count += 1
            return ModelVersion.VERSION_A
        else:
            self.version_b_count += 1
            return ModelVersion.VERSION_B
    
    def get_stats(self) -> Dict:
        total = self.version_a_count + self.version_b_count
        return {
            "version_a_count": self.version_a_count,
            "version_b_count": self.version_b_count,
            "version_a_ratio": self.version_a_count / total if total > 0 else 0,
            "version_b_ratio": self.version_b_count / total if total > 0 else 0,
        }
