from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, JSON, Float, Text
from typing import TYPE_CHECKING

class Evaluation(Base):
    __tablename__ = "evaluations"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    step_id: Mapped[int] = mapped_column(Integer, ForeignKey("steps.id"), index=True)
    
    rubric_scores_json: Mapped[dict] = mapped_column(JSON)
    overall_score: Mapped[float] = mapped_column(Float)
    evidence_json: Mapped[dict] = mapped_column(JSON)
    feedback: Mapped[str] = mapped_column(Text)
    confidence: Mapped[float] = mapped_column(Float)
