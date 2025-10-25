from sqlalchemy import Column, Integer, String, Date, Float, TIMESTAMP, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from pydantic import BaseModel, Field
from datetime import date, datetime
from typing import Optional
from sqlalchemy.orm import relationship
from app.database import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    nationalId = Column(String(20), nullable=True)
    firstname = Column(String(50), nullable=True)
    lastname = Column(String(50), nullable=True)
    ARTNumber = Column(String(50), nullable=True)
    gender = Column(String(50), nullable=True)
    dateOfBirth = Column(Date, nullable=True)
    age = Column(Integer, nullable=True)
    dateOfBirthEstimated = Column(Integer, nullable=True)
    dateStartedART = Column(Date, nullable=True)
    patientPregnant = Column(Integer, nullable=True)
    pregnantDueDate = Column(Date, nullable=True)
    dateCreated = Column(TIMESTAMP, server_default=func.now(), nullable=False)
    
    test_monitorings = relationship("TestMonitoring", back_populates="patient", cascade="all, delete-orphan")
    adherences = relationship("Adherence", back_populates="patient", cascade="all, delete-orphan")
    adherence_questions = relationship("AdherenceQuestion", back_populates="patient", cascade="all, delete-orphan")