from kafka import KafkaProducer
import json
import time
import random
from datetime import datetime
from ..config import config
import logging

logger = logging.getLogger(__name__)

class EventProducer:
    def __init__(self):
        self.producer = KafkaProducer(
            bootstrap_servers=config.kafka_bootstrap_servers,
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
    
    def generate_transaction_event(self) -> dict:
        return {
            "user_id": random.randint(1, 1000),
            "transaction_id": int(time.time() * 1000),
            "transaction_amount": round(random.uniform(5, 5000), 2),
            "transaction_merchant_category": random.choice(
                ["retail", "food", "travel", "entertainment", "utilities"]
            ),
            "transaction_distance_from_home": round(random.uniform(0, 500), 2),
            "timestamp": datetime.now().isoformat(),
        }
    
    def produce_events(self, num_events: int = 100, delay: float = 0.1):
        for _ in range(num_events):
            event = self.generate_transaction_event()
            self.producer.send(config.kafka_topic, value=event)
            logger.info(f"Produced event: {event['transaction_id']}")
            time.sleep(delay)
        
        self.producer.flush()
    
    def close(self):
        self.producer.close()
