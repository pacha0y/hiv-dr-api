from sqlalchemy import Column, Enum, ForeignKey, Integer, DateTime, func, String
from app.database import Base
from app.models.application import Status
from sqlalchemy.orm import relationship

class ApplicationStatus(Base):
    __tablename__ = "application_statuses"

    id = Column(Integer, primary_key=True, index=True)
    applicationId = Column(Integer, ForeignKey("applications.id"))
    status = Column(Enum(Status), default=Status.NEW)
    startDate = Column(DateTime)
    endDate = Column(DateTime, nullable=True)
    creator = Column(String)
    createdAt = Column(DateTime, server_default=func.now())
    updatedAt = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    application = relationship("Application", back_populates="statuses")