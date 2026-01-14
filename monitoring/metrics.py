from prometheus_client import Counter, Histogram, Gauge
import time
from functools import wraps

prediction_counter = Counter(
    'model_predictions_total',
    'Total number of predictions',
    ['model_name', 'version']
)

prediction_latency = Histogram(
    'model_prediction_latency_seconds',
    'Prediction latency in seconds',
    ['model_name']
)

active_requests = Gauge(
    'model_active_requests',
    'Number of active prediction requests',
    ['model_name']
)

def track_prediction(model_name: str, version: str = "v1"):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            active_requests.labels(model_name=model_name).inc()
            start_time = time.time()
            
            try:
                result = await func(*args, **kwargs)
                prediction_counter.labels(
                    model_name=model_name,
                    version=version
                ).inc()
                return result
            finally:
                duration = time.time() - start_time
                prediction_latency.labels(model_name=model_name).observe(duration)
                active_requests.labels(model_name=model_name).dec()
        
        return wrapper
    return decorator
