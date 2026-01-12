from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, JSON, ARRAY, Text
from pgvector.sqlalchemy import Vector
from typing import List, Optional, Any

class InterviewTemplate(Base):
    __tablename__ = "interview_templates"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    org_id: Mapped[int] = mapped_column(Integer, ForeignKey("organizations.id"), index=True)
    
    role_level: Mapped[str] = mapped_column(String) # intern, junior, mid, senior
    company_type: Mapped[str] = mapped_column(String) # startup, midsize, faang
    tech_stacks: Mapped[List[str]] = mapped_column(ARRAY(String))
    
    config_json: Mapped[dict] = mapped_column(JSON)
    version: Mapped[int] = mapped_column(Integer, default=1)
    status: Mapped[str] = mapped_column(String, default="DRAFT") # DRAFT, PUBLISHED, ARCHIVED
    
    job_description_id: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey("job_descriptions.id"))
    job_description: Mapped["JobDescription"] = relationship("JobDescription")
    
    rubric_template_id: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey("rubric_templates.id"))
    rubric_template: Mapped["RubricTemplate"] = relationship("RubricTemplate")

class JobDescription(Base):
    __tablename__ = "job_descriptions"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    org_id: Mapped[int] = mapped_column(Integer, ForeignKey("organizations.id"), index=True)
    
    raw_text: Mapped[str] = mapped_column(Text)
    structured_json: Mapped[dict] = mapped_column(JSON)
    embedding: Mapped[Any] = mapped_column(Vector(1536))

class RubricTemplate(Base):
    __tablename__ = "rubric_templates"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    org_id: Mapped[int] = mapped_column(Integer, ForeignKey("organizations.id"), index=True)
    
    criteria_json: Mapped[dict] = mapped_column(JSON)
    version: Mapped[int] = mapped_column(Integer, default=1)
