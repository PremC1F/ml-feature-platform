from kafka import KafkaConsumer
import json
from redis import Redis
from datetime import datetime
from ..config import config
import logging

logger = logging.getLogger(__name__)

class FeatureProcessor:
    def __init__(self):
        self.consumer = KafkaConsumer(
            config.kafka_topic,
            bootstrap_servers=config.kafka_bootstrap_servers,
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            auto_offset_reset='latest',
            group_id='feature_processor'
        )
        self.redis_client = Redis(
            host=config.redis_host,
            port=config.redis_port,
            decode_responses=True
        )
    
    def compute_features(self, event: dict) -> dict:
        user_id = event["user_id"]
        
        transaction_count_key = f"user:{user_id}:transaction_count"
        current_count = self.redis_client.get(transaction_count_key)
        transaction_count = int(current_count) + 1 if current_count else 1
        self.redis_client.set(transaction_count_key, transaction_count)
        
        avg_amount_key = f"user:{user_id}:avg_amount"
        current_avg = self.redis_client.get(avg_amount_key)
        
        if current_avg:
            new_avg = (float(current_avg) * (transaction_count - 1) + event["transaction_amount"]) / transaction_count
        else:
            new_avg = event["transaction_amount"]
        
        self.redis_client.set(avg_amount_key, new_avg)
        
        return {
            "user_id": user_id,
            "user_transaction_count": transaction_count,
            "user_avg_transaction_amount": new_avg,
            "transaction_amount": event["transaction_amount"],
            "transaction_merchant_category": event["transaction_merchant_category"],
            "transaction_distance_from_home": event["transaction_distance_from_home"],
        }
    
    def process_stream(self):
        logger.info("Starting feature processor")
        for message in self.consumer:
            event = message.value
            features = self.compute_features(event)
            logger.info(f"Processed features for user {features['user_id']}")
    
    def close(self):
        self.consumer.close()
        self.redis_client.close()
