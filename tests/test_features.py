import pytest
from streaming.processors.feature_processor import FeatureProcessor

def test_feature_computation():
    processor = FeatureProcessor()
    
    event = {
        "user_id": 123,
        "transaction_amount": 100.0,
        "transaction_merchant_category": "retail",
        "transaction_distance_from_home": 5.0
    }
    
    features = processor.compute_features(event)
    
    assert "user_id" in features
    assert "user_transaction_count" in features
    assert features["transaction_amount"] == 100.0
    
    processor.close()
