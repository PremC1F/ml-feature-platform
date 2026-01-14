from pydantic_settings import BaseSettings

class ServingConfig(BaseSettings):
    ray_address: str = "auto"
    num_replicas: int = 2
    
    class Config:
        env_file = ".env"

config = ServingConfig()
