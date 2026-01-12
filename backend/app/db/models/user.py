from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Boolean, ForeignKey, Integer
import enum
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .org import Organization

class UserRole(str, enum.Enum):
    EMPLOYER_ADMIN = "EMPLOYER_ADMIN"
    EMPLOYER_MEMBER = "EMPLOYER_MEMBER"
    CANDIDATE = "CANDIDATE"
    PLATFORM_ADMIN = "PLATFORM_ADMIN"

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String)
    full_name: Mapped[str] = mapped_column(String, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    role: Mapped[UserRole] = mapped_column(String, default=UserRole.CANDIDATE)
    
    org_id: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey("organizations.id"), nullable=True)
    organization: Mapped[Optional["Organization"]] = relationship("Organization", back_populates="users")
