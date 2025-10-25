import enum
from sqlalchemy import Column, DateTime, Integer, String, Enum, func
from app.database import Base

class Drug(Base):
    __tablename__ = "drugs"

    id = Column(Integer, primary_key=True, index=True)
    drugName = Column(String, index=True, nullable=False)
    groupNumber = Column(Integer, index=True, nullable=False)
    
    createdAt = Column(DateTime, server_default=func.now())
    updatedAt = Column(DateTime, server_default=func.now(), onupdate=func.now()) 
