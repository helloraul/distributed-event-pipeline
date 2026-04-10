from pydantic import BaseModel
from uuid import uuid4

class Event(BaseModel):
    event_id: str = str(uuid4())
    event_type: str
    source: str
    payload: dict
