from sqlalchemy import Column, ForeignKey, Integer, String, DateTime, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime
from typing import Optional
from app.database import Base
from sqlalchemy.orm import relationship

class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    applicationID = Column(Integer, ForeignKey("applications.id"), nullable=False, index=True)
    recommendationDate = Column(DateTime, nullable=True)
    drug1Id = Column(Integer, ForeignKey("drugs.id"), nullable=True)
    drug2Id = Column(Integer, ForeignKey("drugs.id"), nullable=True)
    drug3Id = Column(Integer, ForeignKey("drugs.id"), nullable=True)
    drug4Id = Column(Integer, ForeignKey("drugs.id"), nullable=True)
    drug5Id = Column(Integer, ForeignKey("drugs.id"), nullable=True)
    other = Column(String(255), nullable=True)
    notes = Column(String(255), nullable=True)
    vLDateAfterRecommendation = Column(DateTime, nullable=True)
    vLResults = Column(String(255), nullable=True)
    createdBy = Column(String(255), nullable=True)
    dateCreated = Column(TIMESTAMP, nullable=False, server_default=func.now())

    drug1 = relationship("Drug", foreign_keys=[drug1Id], back_populates="recommendations1")
    drug2 = relationship("Drug", foreign_keys=[drug2Id], back_populates="recommendations2")
    drug3 = relationship("Drug", foreign_keys=[drug3Id], back_populates="recommendations3")
    drug4 = relationship("Drug", foreign_keys=[drug4Id], back_populates="recommendations4")
    drug5 = relationship("Drug", foreign_keys=[drug5Id], back_populates="recommendations5")
    application = relationship("Application", back_populates="recommendations")