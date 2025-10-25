from sqlalchemy import Column, ForeignKey, Integer, String, DateTime, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime
from typing import Optional
from app.database import Base
from sqlalchemy.orm import relationship

class MutationScore(Base):
    __tablename__ = "mutation_scores"

    MutationScoreID = Column(Integer, primary_key=True, autoincrement=True, index=True)
    ApplicationID = Column(Integer, ForeignKey("applications.id"), nullable=True, index=True)
    ResultsDate = Column(DateTime, nullable=True)
    drugId = Column(Integer, ForeignKey("drugs.id"), nullable=True)
    DateAmplified = Column(DateTime, nullable=True)
    CreatedBy = Column(String(255), nullable=True)
    DateCreated = Column(TIMESTAMP, nullable=False, server_default=func.now())

    drug = relationship("Drug", back_populates="mutation_scores")
    application = relationship("Application", back_populates="mutation_scores")