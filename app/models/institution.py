from sqlalchemy import Column, Integer, String, Date, Numeric, DateTime, ForeignKey, func
from sqlalchemy.ext.declarative import declarative_base
from pydantic import BaseModel, Field
from typing import Optional
from app.database import Base
from sqlalchemy.orm import relationship

class Institution(Base):
    __tablename__ = "institutions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    address = Column(String(255), nullable=True)
    phone = Column(String(50), nullable=True)
    email = Column(String(100), nullable=True)
    website = Column(String(100), nullable=True)
    createdAt = Column(DateTime, server_default=func.now())
    createdBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    updatedAt = Column(DateTime, server_default=func.now(), onupdate=func.now())
    updatedBy = Column(Integer, ForeignKey("users.id"), nullable=True)

    creator = relationship("User", foreign_keys=[createdBy])
    updater = relationship("User", foreign_keys=[updatedBy])