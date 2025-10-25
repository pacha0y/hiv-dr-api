from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base
from sqlalchemy.orm import relationship

class TBHistory(Base):
    __tablename__ = "tb_histories"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    patientId = Column(Integer, ForeignKey("patients.id"), nullable=True, index=True)
    tbRegimen = Column(Integer, ForeignKey("regimens.id"), nullable=False)
    startDate = Column(DateTime, nullable=False)
    endDate = Column(DateTime, nullable=True)
    artRegimen = Column(Integer, ForeignKey("regimens.id"), nullable=False)
    additionalDrug = Column(Integer, ForeignKey("drugs.id"), nullable=True)
    createdAt = Column(DateTime, server_default=func.now())
    createdBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    updatedAt = Column(DateTime, server_default=func.now(), onupdate=func.now)
    updatedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    voided = Column(Integer, nullable=True, default=0)
    voidedBy = Column(Integer, ForeignKey("users.id"), nullable=True)
    voidedAt = Column(DateTime, nullable=True)
    voidReason = Column(String(255), nullable=True)

    patient = relationship("Patient", foreign_keys=[patientId])
    tbRegimenRel = relationship("Regimen", foreign_keys=[tbRegimen])
    additionalDrugRel = relationship("Drug", foreign_keys=[additionalDrug])
    artRegimenRel = relationship("Regimen", foreign_keys=[artRegimen])    
    created_by_user = relationship("User", foreign_keys=[createdBy])
    updated_by_user = relationship("User", foreign_keys=[updatedBy])
    voided_by_user = relationship("User", foreign_keys=[voidedBy])