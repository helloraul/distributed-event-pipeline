import os

class Settings:
    kafka_bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    event_topic = os.getenv("EVENT_TOPIC", "orders")

settings = Settings()
