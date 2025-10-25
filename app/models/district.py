from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Date, Enum, JSON, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
import enum
from app.database import Base

class District(Base):
    __tablename__ = "districts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=True)
    regionId = Column(Integer, ForeignKey("regions.id"), nullable=True)
    createdAt = Column(DateTime, nullable=True, default=func.now())
    createdBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    updatedAt = Column(DateTime, nullable=True, onupdate=func.now())
    updatedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    voided = Column(Integer, nullable=True)
    voidedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    voidedAt = Column(DateTime, nullable=True)
    voidReason = Column(String(255), nullable=True)

    region = relationship("Region", foreign_keys=[regionId])
    creator = relationship("User", foreign_keys=[createdBy])
    updater = relationship("User", foreign_keys=[updatedBy])
    voider = relationship("User", foreign_keys=[voidedBy])

    facilities = relationship("Facility", back_populates="district")

