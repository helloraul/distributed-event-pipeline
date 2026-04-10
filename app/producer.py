from kafka import KafkaProducer
import json
from app.config import settings

class EventProducer:
    def __init__(self):
        self.producer = KafkaProducer(
            bootstrap_servers=settings.kafka_bootstrap_servers,
            value_serializer=lambda v: json.dumps(v).encode("utf-8"),
        )

    def publish(self, event):
        self.producer.send(settings.event_topic, event.model_dump())
        self.producer.flush()
