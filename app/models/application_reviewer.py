from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Date, Enum, JSON, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from app.database import Base

class ApplicationReviewer(Base):
    __tablename__ = "application_reviewer"

    id = Column(Integer, primary_key=True, index=True)
    applicationId = Column(Integer, ForeignKey("applications.id"), nullable=False)
    reviewerId = Column(Integer, ForeignKey("people.id"), nullable=False)
    is_lead = Column(Boolean, default=False)
    comment = Column(Text, nullable=True)
    review_status = Column(String, default="pending")
    reviewed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())

    
    reviewer = relationship("Person", back_populates="application_reviews")
    application = relationship("Application", back_populates="application_reviews")
    