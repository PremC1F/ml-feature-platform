import pytest
from serving.ab_testing.traffic_splitter import TrafficSplitter, ModelVersion

def test_traffic_splitter():
    splitter = TrafficSplitter(split_ratio=0.5)
    
    version = splitter.route_request(user_id=123)
    assert version in [ModelVersion.VERSION_A, ModelVersion.VERSION_B]
    
    stats = splitter.get_stats()
    assert "version_a_count" in stats
    assert "version_b_count" in stats
    assert stats["version_a_count"] + stats["version_b_count"] == 1

def test_traffic_splitter_consistency():
    splitter = TrafficSplitter(split_ratio=0.5)
    
    version1 = splitter.route_request(user_id=456)
    version2 = splitter.route_request(user_id=456)
    
    assert version1 == version2
