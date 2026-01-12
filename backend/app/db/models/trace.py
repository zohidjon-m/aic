from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, ForeignKey, JSON, Float
from typing import Optional

class Trace(Base):
    __tablename__ = "traces"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    session_id: Mapped[int] = mapped_column(Integer, ForeignKey("sessions.id"), index=True)
    step_id: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey("steps.id"), nullable=True)
    
    component: Mapped[str] = mapped_column(String) # e.g. SpecInterpreterAgent
    input_json: Mapped[dict] = mapped_column(JSON)
    output_json: Mapped[dict] = mapped_column(JSON)
    latency_ms: Mapped[float] = mapped_column(Float)
    tokens_cost: Mapped[float] = mapped_column(Float, default=0.0)
    model_name: Mapped[str] = mapped_column(String)
