from datetime import date, datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr

class DrugBase(BaseModel):
    drugName: str
    groupNumber: int
    units: Optional[str] = None
    createdAt: Optional[datetime] = None
    updatedAt: Optional[datetime] = None

class DrugCreate(DrugBase):
    pass

class DrugResponse(DrugBase):
    id: int

    class Config:
        from_attributes = True