from sqlalchemy import Column, Integer, String, Date, Numeric, DateTime, ForeignKey, func
from sqlalchemy.ext.declarative import declarative_base
from pydantic import BaseModel, Field
from typing import Optional
from app.database import Base
from sqlalchemy.orm import relationship

class OwnerShip(str):
    GOVERNMENT = "Government/Public"
    PRIVATE = "Private for profit"
    CHAM = "Christian Health Association of Malawi (CHAM)"
    NGO = "NGO"
    OTHER = "Other"

class Type(str):
    HOSPITAL = "Hospital"
    HEALTH_CENTER = "Health Center"
    HEALTH_POST = "Health Post"
    RURAL = "Rural/Community Hospital"
    DISPENSARY = "Dispensary"
    CLINIC = "Clinic"
    OTHER = "Other Hospital"

class Facility(Base):
    __tablename__ = "facilities"

    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(255), nullable=True)
    name = Column(String(255), nullable=True)
    facilityNameShort = Column(String(255), nullable=True)
    ownership = Column(String(255), nullable=True)
    type = Column(String(255), nullable=True)
    status = Column(String(255), nullable=True)
    zone = Column(String(255), nullable=True)
    districtId = Column(Integer, ForeignKey("districts.id"), nullable=False)
    dateOpened = Column(String(255), nullable=True)
    latitude = Column(String(255), nullable=True)
    longitude = Column(String(255), nullable=True)
    createdAt = Column(DateTime, server_default=func.now())
    createdBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    updatedAt = Column(DateTime, server_default=func.now(), onupdate=func.now())
    updatedBy = Column(Integer, ForeignKey("users.id"), nullable=True)

    district = relationship("District", foreign_keys=[districtId])
    creator = relationship("User", foreign_keys=[createdBy])
    updater = relationship("User", foreign_keys=[updatedBy])
