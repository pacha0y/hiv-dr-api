from sqlalchemy import Column, Integer, String, DateTime, func
from app.database import Base
from sqlalchemy.orm import relationship
from app.models.user_role import userRole

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(String(255), nullable=True)
    createdBy = Column(Integer, nullable=True)
    createdAt = Column(DateTime(timezone=True), server_default=func.now())
    updatedBy = Column(Integer, nullable=True)
    updatedAt = Column(DateTime(timezone=True), onupdate=func.now())
    retired = Column(Integer, default=0)  # 0 for active, 1 for retired
    retiredBy = Column(Integer, nullable=True)
    retiredAt = Column(DateTime(timezone=True), nullable=True)
    retireReason = Column(String(255), nullable=True)

    users = relationship(
        "User",
        secondary=userRole,
        back_populates="roles",
        lazy="selectin"
    )
