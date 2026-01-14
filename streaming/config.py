from pydantic_settings import BaseSettings
from typing import List

class StreamingConfig(BaseSettings):
    kafka_bootstrap_servers: List[str] = ["localhost:9092"]
    kafka_topic: str = "transactions"
    redis_host: str = "localhost"
    redis_port: int = 6379
    batch_size: int = 100
    
    class Config:
        env_file = ".env"

config = StreamingConfig()
