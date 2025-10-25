import sqlalchemy
from sqlalchemy import Column, ForeignKey, Integer, String, DateTime, TIMESTAMP
from sqlalchemy.sql import func
from app.database import Base
from sqlalchemy.orm import relationship

class Adherence(Base):
    __tablename__ = "adherence"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    patientId = Column(Integer, ForeignKey("patients.id"), nullable=True, index=True)
    scheduledVisitDate = Column(DateTime, nullable=True)
    actualVisitDate = Column(DateTime, nullable=True)
    doseMissed = Column(Integer, nullable=True)
    adherenceChallenges = Column(String(100), nullable=True)

    patient = relationship("Patient", foreign_keys=[patientId])
    