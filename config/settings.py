from dotenv import load_dotenv
import os

load_dotenv()

GCP_PROJECT = os.getenv("GCP_PROJECT")
BUCKET_NAME = os.getenv("BUCKET_NAME")
BQ_DATASET = os.getenv("BQ_DATASET")
BQ_TABLE = os.getenv("BQ_TABLE")
PUBSUB_TOPIC = os.getenv("PUBSUB_TOPIC")
GOOGLE_APPLICATION_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
LOCATION = os.getenv("LOCATION")
AIRFLOW_HOME = os.getenv("AIRFLOW_HOME")
GOOGLE_MAP_API_KEY = os.getenv("GOOGLE_MAP_API_KEY")

required = [GCP_PROJECT, BUCKET_NAME, BQ_DATASET, BQ_TABLE, PUBSUB_TOPIC, GOOGLE_APPLICATION_CREDENTIALS]
missing = [var for var, val in zip(["GCP_PROJECT", "BUCKET_NAME", "BQ_DATASET", "BQ_TABLE", "PUBSUB_TOPIC", "GOOGLE_APPLICATION_CREDENTIALS"], required) if not val]

if missing:
    raise EnvironmentError(f"Missing environment variables: {', '.join(missing)}")
