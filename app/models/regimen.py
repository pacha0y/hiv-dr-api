import enum
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Enum, func
from app.database import Base
from sqlalchemy.orm import relationship

class Regimen(Base):
    __tablename__ = "regimens"

    id = Column(Integer, primary_key=True, index=True)
    regimenName = Column(String, index=True, nullable=False)
    desc = Column(String(255), index=True, nullable=True)
    program = Column(String(100), index=True, nullable=False)
    
    createdAt = Column(DateTime, server_default=func.now())
    createdBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    updatedAt = Column(DateTime, server_default=func.now(), onupdate=func.now())
    updatedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    voided = Column(Integer, nullable=True, default=0)
    voidedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    voidedAt = Column(DateTime, nullable=True)
    voidReason = Column(String(255), nullable=True)

    created_by_user = relationship("User", foreign_keys=[createdBy])
    updated_by_user = relationship("User", foreign_keys=[updatedBy])
    voided_by_user = relationship("User", foreign_keys=[voidedBy])