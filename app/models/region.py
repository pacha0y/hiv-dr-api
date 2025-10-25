from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Date, Enum, JSON, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
import enum
from app.database import Base

class Region(Base):
    __tablename__ = "regions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=True)
    createdAt = Column(DateTime, server_default=func.now())
    createdBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    updatedAt = Column(DateTime, server_default=func.now(), onupdate=func.now())
    updatedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    voided = Column(Integer, nullable=True, default=0)
    voidedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    voidedAt = Column(DateTime, nullable=True)
    voidReason = Column(String(255), nullable=True)

    districts = relationship("District", back_populates="region")