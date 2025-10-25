from sqlalchemy import Column, Integer, String, DateTime, TIMESTAMP, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime
from typing import Optional
from app.database import Base
from sqlalchemy.orm import relationship

class ARTInterruption(Base):
    __tablename__ = "art_interruptions"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    patientId = Column(Integer, ForeignKey("patients.id"), nullable=True, index=True)
    dateStopped = Column(DateTime, nullable=True)
    duration = Column(Integer, nullable=True)
    durationNumber = Column(Integer, nullable=True)
    reasonForStopping = Column(String(255), nullable=True)

    patient = relationship("Patient", foreign_keys=[patientId])
    