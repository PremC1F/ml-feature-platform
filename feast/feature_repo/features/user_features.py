from feast import Entity, FeatureView, Field, FileSource
from feast.types import Float32, Int64, String
from datetime import timedelta

user_entity = Entity(
    name="user_id",
    join_keys=["user_id"],
    description="User identifier"
)

user_source = FileSource(
    path="../data/sample_data.parquet",
    timestamp_field="event_timestamp",
)

user_features = FeatureView(
    name="user_features",
    entities=[user_entity],
    ttl=timedelta(days=1),
    schema=[
        Field(name="user_age", dtype=Int64),
        Field(name="user_account_age_days", dtype=Int64),
        Field(name="user_transaction_count", dtype=Int64),
        Field(name="user_avg_transaction_amount", dtype=Float32),
        Field(name="user_country", dtype=String),
    ],
    source=user_source,
)
