from typing import Optional
from pydantic import BaseModel


class EventCreate(BaseModel):
    event_type: str
    payload: Optional[dict] = None


class Event(BaseModel):
    ...
