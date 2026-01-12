from pydantic import BaseModel, ConfigDict
from typing import List, Optional, Dict, Any

class JobDescriptionCreate(BaseModel):
    raw_text: str

class TemplateBase(BaseModel):
    role_level: str
    company_type: str
    tech_stacks: List[str]
    config_json: Dict[str, Any] = {}

class TemplateCreate(TemplateBase):
    job_description: JobDescriptionCreate

class TemplateUpdate(BaseModel):
    status: Optional[str] = None # DRAFT, PUBLISHED, ARCHIVED
    config_json: Optional[Dict[str, Any]] = None

class TemplateOut(TemplateBase):
    id: int
    org_id: int
    version: int
    status: str
    job_description_id: Optional[int]
    
    model_config = ConfigDict(from_attributes=True)
