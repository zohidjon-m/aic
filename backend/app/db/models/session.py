from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, DateTime, JSON
from typing import Optional, List
from datetime import datetime

class Session(Base):
    __tablename__ = "sessions"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    room_id: Mapped[int] = mapped_column(Integer, ForeignKey("rooms.id"), index=True)
    candidate_user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), index=True)
    
    status: Mapped[str] = mapped_column(String) # CREATED, IN_PROGRESS, PROCESSING, COMPLETED, ABORTED
    started_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))
    finished_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))
    
    current_step_id: Mapped[Optional[int]] = mapped_column(Integer, nullable=True) # ID of the current step
    spec_snapshot_json: Mapped[dict] = mapped_column(JSON)
    seed: Mapped[int] = mapped_column(Integer) # For deterministic generation
    
    steps: Mapped[List["Step"]] = relationship("Step", back_populates="session")
    scorecard: Mapped["Scorecard"] = relationship("Scorecard", back_populates="session", uselist=False)
