# ML Feature Platform

Production ML infrastructure with real-time feature store, streaming pipelines, and multi-model serving with A/B testing.

## Architecture

Kafka streams transaction events to feature processors that compute real-time features stored in Redis via Feast. Multiple ML models (fraud detection, recommendation, forecasting) share the same feature infrastructure. Ray Serve handles model deployment with A/B testing and Prometheus monitoring.

## Features

- Real-time feature computation from streaming data
- Feast feature store with online and offline serving
- Multi-model deployment with shared features
- A/B testing framework with traffic splitting
- Prometheus metrics for monitoring
- MLflow experiment tracking

## Tech Stack

Feast, Redis, Kafka, Ray Serve, MLflow, FastAPI, Scikit-learn

## Setup

Clone repository:
```bash
git clone https://github.com/yourusername/ml-feature-platform.git
cd ml-feature-platform
```

Generate sample data:
```bash
python scripts/generate_data.py
```

Train models:
```bash
python scripts/train_models.py
```

Run with Docker:
```bash
docker-compose up
```

Or run locally:
```bash
pip install -r requirements.txt
uvicorn api.main:app --reload
```

## Usage

Fraud detection prediction:
```bash
curl -X POST "http://localhost:8000/api/predict/fraud" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 123,
    "features": {
      "user_transaction_count": 50,
      "user_avg_transaction_amount": 200.0,
      "transaction_amount": 1000.0,
      "transaction_distance_from_home": 100.0
    }
  }'
```

Get A/B test statistics:
```bash
curl "http://localhost:8000/api/ab-test/stats"
```

View metrics:
```bash
curl "http://localhost:8000/metrics"
```

## Performance

- Feature computation latency: 5-10ms
- Model inference latency: 20-50ms
- Streaming throughput: 10k events/sec
- A/B test traffic split: 50/50

## Future Improvements

- Add feature drift detection
- Implement model retraining pipelines
- Add more sophisticated A/B testing with multi-armed bandits
- Integrate with Kubernetes for production deployment
