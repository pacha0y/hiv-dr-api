from dataclasses import Field
from datetime import date, datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr
from sqlalchemy import Integer

class ARTInterruptionBase(BaseModel):
    patientId: int
    dateStopped: Optional[date]
    duration: Optional[int]
    durationNumber: Optional[int]
    reasonForStopping: Optional[str]

class ARTInterruptionCreate(ARTInterruptionBase):
    pass

class ARTInterruptionResponse(ARTInterruptionBase):
    id: int

    class Config:
        from_attributes = True
