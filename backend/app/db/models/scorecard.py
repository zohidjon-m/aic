from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, JSON, Float
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .session import Session

class Scorecard(Base):
    __tablename__ = "scorecards"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    session_id: Mapped[int] = mapped_column(Integer, ForeignKey("sessions.id"), unique=True, index=True)
    
    competency_breakdown_json: Mapped[dict] = mapped_column(JSON)
    overall_score: Mapped[float] = mapped_column(Float)
    summary_json: Mapped[dict] = mapped_column(JSON)
    
    session: Mapped["Session"] = relationship("Session", back_populates="scorecard")
