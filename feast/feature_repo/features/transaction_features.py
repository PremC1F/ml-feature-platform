from feast import Entity, FeatureView, Field, FileSource
from feast.types import Float32, Int64, String
from datetime import timedelta

transaction_entity = Entity(
    name="transaction_id",
    join_keys=["transaction_id"],
    description="Transaction identifier"
)

transaction_source = FileSource(
    path="../data/sample_data.parquet",
    timestamp_field="event_timestamp",
)

transaction_features = FeatureView(
    name="transaction_features",
    entities=[transaction_entity],
    ttl=timedelta(hours=1),
    schema=[
        Field(name="transaction_amount", dtype=Float32),
        Field(name="transaction_merchant_category", dtype=String),
        Field(name="transaction_distance_from_home", dtype=Float32),
        Field(name="transaction_hour", dtype=Int64),
        Field(name="transaction_day_of_week", dtype=Int64),
    ],
    source=transaction_source,
)
