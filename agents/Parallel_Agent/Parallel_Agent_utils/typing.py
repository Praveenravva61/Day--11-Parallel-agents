import uuid
from typing import Literal
from Pydantic import BaseModel, Field

class Feedback(BaseModel):
    """ Represents a feedback for a conversation"""
    
    score: int | float
    text: str | None= ""
    log_type: Literal['feedback'] = "feedback"
    service_name: Literal["parallel agent"] = "parallel agent"
    user_id: Field(default_factory=lambda: str(uuid.uuid4()))
    session_id: Field(default_factory=lambda: str(uuid.uuid4()))