from pydantic import BaseModel
from typing import Optional
from modells import EventStatus
from datetime import date


class EventUpdate(BaseModel):
    eventName: Optional[str]
    eventDate:Optional[date]
    venue: Optional[str]
    eventStatus: Optional[EventStatus]