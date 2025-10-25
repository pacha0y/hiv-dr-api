# File: app/models/adherence_question.py
from sqlalchemy import Column, ForeignKey, Integer, String, DateTime, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime
from typing import Optional
from app.database import Base
from sqlalchemy.orm import relationship

class AdherenceQuestion(Base):
    __tablename__ = "adherence_questions"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    patientId = Column(Integer, ForeignKey("patients.id"), nullable=True, index=True)
    lastMonthMissedDose = Column(Integer, nullable=True)
    lastWeekMissedDose = Column(Integer, nullable=True)
    adherenceLastSession = Column(Integer, nullable=True)
    lastDateOfSession = Column(DateTime, nullable=True)
    outcome = Column(Integer, nullable=True)
    hivDisclosure = Column(Integer, nullable=True)
    swallowTabs = Column(Integer, nullable=True)
    # createdBy = Column(String(255), nullable=True)
    # dateCreated = Column("DateCreated", TIMESTAMP, nullable=False, server_default=func.now())

    patient = relationship("Patient", foreign_keys=[patientId])