from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, JSON
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from .session import Session

class Step(Base):
    __tablename__ = "steps"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    session_id: Mapped[int] = mapped_column(Integer, ForeignKey("sessions.id"), index=True)
    
    index: Mapped[int] = mapped_column(Integer)
    type: Mapped[str] = mapped_column(String) # TEXT, CODE
    content_json: Mapped[dict] = mapped_column(JSON)
    status: Mapped[str] = mapped_column(String) # READY, SUBMITTED, EVALUATING, SCORED
    
    session: Mapped["Session"] = relationship("Session", back_populates="steps")
    # submission: Mapped["Submission"] = relationship("Submission", back_populates="step", uselist=False)
