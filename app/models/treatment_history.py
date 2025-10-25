from sqlalchemy import Column, Integer, String, DateTime, TIMESTAMP, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime
from typing import Optional
from app.database import Base
from sqlalchemy.orm import relationship

class TreatmentHistory(Base):
    __tablename__ = "treatment_histories"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    patientId = Column(Integer, ForeignKey("patients.id"), nullable=True, index=True)
    drug1Id = Column(Integer, ForeignKey("drugs.id"), nullable=False)
    drug2Id = Column(Integer, ForeignKey("drugs.id"), nullable=True)
    drug3Id = Column(Integer, ForeignKey("drugs.id"), nullable=True)
    additionalDrug = Column(Integer, ForeignKey("drugs.id"), nullable=True)
    startDate = Column(DateTime, nullable=False)
    endDate = Column(DateTime, nullable=True)
    reasonForStopping = Column(String(255), nullable=True)

    patient = relationship("Patient", foreign_keys=[patientId])
    drug1 = relationship("Drug", foreign_keys=[drug1Id])
    drug2 = relationship("Drug", foreign_keys=[drug2Id])
    drug3 = relationship("Drug", foreign_keys=[drug3Id])
    additionalDrugRel = relationship("Drug", foreign_keys=[additionalDrug])