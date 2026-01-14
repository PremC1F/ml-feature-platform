import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path

def generate_sample_data(n_records: int = 10000) -> pd.DataFrame:
    np.random.seed(42)
    
    base_time = datetime.now()
    
    data = {
        "event_timestamp": [base_time - timedelta(hours=i) for i in range(n_records)],
        "user_id": np.random.randint(1, 1000, n_records),
        "transaction_id": range(n_records),
        "user_age": np.random.randint(18, 80, n_records),
        "user_account_age_days": np.random.randint(1, 3650, n_records),
        "user_transaction_count": np.random.randint(1, 500, n_records),
        "user_avg_transaction_amount": np.random.uniform(10, 1000, n_records),
        "user_country": np.random.choice(["US", "UK", "CA", "AU", "DE"], n_records),
        "transaction_amount": np.random.uniform(5, 5000, n_records),
        "transaction_merchant_category": np.random.choice(
            ["retail", "food", "travel", "entertainment", "utilities"], n_records
        ),
        "transaction_distance_from_home": np.random.uniform(0, 500, n_records),
        "transaction_hour": np.random.randint(0, 24, n_records),
        "transaction_day_of_week": np.random.randint(0, 7, n_records),
        "is_fraud": np.random.choice([0, 1], n_records, p=[0.98, 0.02]),
    }
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    df = generate_sample_data()
    output_path = Path("feast/data/sample_data.parquet")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(output_path, index=False)
    print(f"Generated {len(df)} records and saved to {output_path}")
