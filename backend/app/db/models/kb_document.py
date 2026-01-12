from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, ForeignKey, Text, JSON
from pgvector.sqlalchemy import Vector
from typing import Any

class KBDocument(Base):
    __tablename__ = "kb_documents"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    org_id: Mapped[int] = mapped_column(Integer, ForeignKey("organizations.id"), index=True)
    
    title: Mapped[str] = mapped_column(String)
    content: Mapped[str] = mapped_column(Text)
    chunk_index: Mapped[int] = mapped_column(Integer)
    embedding: Mapped[Any] = mapped_column(Vector(1536))
    metadata_json: Mapped[dict] = mapped_column(JSON)
