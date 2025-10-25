from pydantic import EmailStr
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Date, Enum, JSON, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from app.database import Base

class Person(Base):
    __tablename__ = "people"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    institutionId = Column(Integer, ForeignKey("institutions.id"), nullable=False)
    facilityId = Column(Integer, ForeignKey("facilities.id"), nullable=False)
    position = Column(String)
    email = Column(String, unique=True, index=True)
    phone = Column(String)
    is_active = Column(Boolean, default=True)
    is_lead = Column(Boolean, default=False)
    createdBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    createdAt = Column(DateTime, server_default=func.now())
    updatedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    updatedAt = Column(DateTime, onupdate=func.now())
    voided = Column(Boolean, default=False)
    voidedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    voidedAt = Column(DateTime, nullable=True)

    institution_rel = relationship("Institution", foreign_keys=[institutionId])
    facility_rel = relationship("Facility", foreign_keys=[facilityId])
    creator = relationship("User", foreign_keys=[createdBy])
    updater = relationship("User", foreign_keys=[updatedBy])
    voider = relationship("User", foreign_keys=[voidedBy])

    application_reviews = relationship("ApplicationReviewer", back_populates="reviewer")
    