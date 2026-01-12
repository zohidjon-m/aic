from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, Dict, Any
from datetime import datetime

class RoomCreate(BaseModel):
    template_id: int
    starts_at: Optional[datetime] = None
    ends_at: Optional[datetime] = None
    attempt_limit: int = 1
    settings_json: Dict[str, Any] = {}

class RoomOut(BaseModel):
    id: int
    org_id: int
    template_id: int
    join_code: str
    starts_at: Optional[datetime]
    ends_at: Optional[datetime]
    settings_json: Dict[str, Any]
    
    model_config = ConfigDict(from_attributes=True)

class InviteCreate(BaseModel):
    email: str

class InviteOut(BaseModel):
    email: str
    token: str
    expires_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
