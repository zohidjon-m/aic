from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, Dict, Any, List
from datetime import datetime
from enum import Enum

class SessionStatus(str, Enum):
    CREATED = "CREATED"
    IN_PROGRESS = "IN_PROGRESS"
    PROCESSING = "PROCESSING" # Orchestrator is thinking/grading
    COMPLETED = "COMPLETED"
    ABORTED = "ABORTED"

class SessionJoin(BaseModel):
    join_code: str
    invite_token: Optional[str] = None

class SessionOut(BaseModel):
    id: int
    room_id: int
    status: SessionStatus
    started_at: Optional[datetime]
    finished_at: Optional[datetime]
    current_step_id: Optional[int]
    
    model_config = ConfigDict(from_attributes=True)

class SessionState(SessionOut):
    """Full UI state payload"""
    current_step: Optional["StepOut"] = None
    steps: List["StepOut"] = [] # History
    
class StepOut(BaseModel):
    id: int
    index: int
    type: str # TEXT, CODE
    content_json: Dict[str, Any]
    status: str
    
    model_config = ConfigDict(from_attributes=True)

class StepSubmit(BaseModel):
    content: str # text or code
    language: Optional[str] = None
    metadata: Dict[str, Any] = {}
