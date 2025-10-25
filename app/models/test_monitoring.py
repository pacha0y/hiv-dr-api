from sqlalchemy import Column, ForeignKey, Integer, String, DateTime, TIMESTAMP, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime
from typing import Optional
from app.database import Base
from sqlalchemy.orm import relationship

class TestMonitoring(Base):
    __tablename__ = "test_monitorings"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    patientId = Column(Integer, ForeignKey("patients.id"), nullable=True, index=True)
    testTypeId = Column(Integer, nullable=True)
    testDate = Column(DateTime, nullable=True)
    result = Column(String, nullable=True)
    # Result2 = Column(Integer, nullable=True)
    # CreatedBy = Column(String(255), nullable=True)
    # DateCreated = Column("DateCreated", TIMESTAMP, nullable=False, server_default=func.now())
    # EditedBy = Column(String(255), nullable=True)
    # DateEdited = Column(DateTime, nullable=True)
    patient = relationship("Patient", foreign_keys=[patientId])