from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Date, Enum, JSON, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
import enum
from app.database import Base

class Status(str, enum.Enum):
    NEW = "new"
    PENDING_REVIEW = "pending review"
    APPROVED = "approved"
    REJECTED = "rejected"
    SAMPLE_SENT = "sample_sent"
    RESULTS_RECEIVED = "results_received"
    RECOMMENDATIONS_MADE = "recommendations_made"

class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    applicationNumber = Column(String, unique=True, index=True, nullable=False)
    applicationDate = Column(DateTime, nullable=True, default=func.now())
    patientId = Column(Integer, ForeignKey("patients.id"), nullable=True)
    facilityId = Column(Integer, ForeignKey("facilities.id"), nullable=True)
    createdAt = Column(DateTime, nullable=True, default=func.now())
    createdBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    updatedAt = Column(DateTime, nullable=True, onupdate=func.now())
    updatedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    voided = Column(Integer, nullable=True)
    voidedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    voidedAt = Column(DateTime, nullable=True)
    voidReason = Column(String(255), nullable=True)

    patient = relationship("Patient", foreign_keys=[patientId])
    facility = relationship("Facility", foreign_keys=[facilityId])
    creator = relationship("User", foreign_keys=[createdBy])
    updater = relationship("User", foreign_keys=[updatedBy])
    voider = relationship("User", foreign_keys=[voidedBy])

    statuses = relationship("ApplicationStatus", back_populates="application", cascade="all, delete-orphan")
    application_reviews = relationship("ApplicationReviewer", back_populates="application")