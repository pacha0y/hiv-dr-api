from datetime import date, datetime
from typing import List, Optional
from pydantic import BaseModel

class ApplicationStatusBase(BaseModel):
    applicationId: int
    status: str  # e.g. "pending", "under_review", "approved", "rejected"
    startDate: datetime
    endDate: Optional[datetime] = None
    creator: str
    createdAt: Optional[datetime] = None
    updatedAt: Optional[datetime] = None

class ApplicationStatusCreate(ApplicationStatusBase):
    pass

class ApplicationStatusResponse(ApplicationStatusBase):
    id: int

    class Config:
        from_attributes = True
