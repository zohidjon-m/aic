from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, JSON, Text
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .step import Step

class Submission(Base):
    __tablename__ = "submissions"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    step_id: Mapped[int] = mapped_column(Integer, ForeignKey("steps.id"), index=True)
    
    annotated_content: Mapped[str] = mapped_column(Text) # text or code
    language: Mapped[str] = mapped_column(String, nullable=True)
    metadata_json: Mapped[dict] = mapped_column(JSON)
    
    # step: Mapped["Step"] = relationship("Step", back_populates="submission")
