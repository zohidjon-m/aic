from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, JSON
from typing import TYPE_CHECKING

class ExecutionResult(Base):
    __tablename__ = "execution_results"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    submission_id: Mapped[int] = mapped_column(Integer, ForeignKey("submissions.id"), index=True)
    
    test_results_json: Mapped[dict] = mapped_column(JSON)
    stdout: Mapped[str] = mapped_column(String, nullable=True)
    stderr: Mapped[str] = mapped_column(String, nullable=True)
    time_ms: Mapped[int] = mapped_column(Integer, nullable=True)
    memory_kb: Mapped[int] = mapped_column(Integer, nullable=True)
