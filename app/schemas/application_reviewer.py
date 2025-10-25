from datetime import date, datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, EmailStr
import enum

class ApplicationReviewerBase(BaseModel):
    applicationId: int
    reviewerId: int
    is_lead: Optional[bool] = False
    comment: Optional[str] = None
    review_status: Optional[str] = "pending"

class ApplicationReviewerCreate(ApplicationReviewerBase):
    pass

class ApplicationReviewerUpdate(BaseModel):
    is_lead: Optional[bool]
    comment: Optional[str]
    review_status: Optional[str]

class ApplicationReviewerResponse(ApplicationReviewerBase):
    id: int
    reviewed_at: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True
