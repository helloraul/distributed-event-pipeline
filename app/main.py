from fastapi import FastAPI
from app.producer import EventProducer
from app.models import Event

app = FastAPI()
producer = EventProducer()

@app.post("/events")
def publish_event(event: Event):
    producer.publish(event)
    return {"status": "published"}
