from pydantic import BaseModel, EmailStr, Field, validator
from datetime import date, datetime
from typing import List, Optional

class InstitutionBase(BaseModel):
    name: str = Field(..., max_length=255)
    address: Optional[str] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=50)
    email: Optional[EmailStr] = Field(None, max_length=100)
    website: Optional[str] = Field(None, max_length=100)

class InstitutionCreate(InstitutionBase):
    pass

class InstitutionResponse(InstitutionBase):
    id: int
    createdAt: Optional[datetime] = None
    createdBy: Optional[int] = None
    updatedAt: Optional[datetime] = None
    updatedBy: Optional[int] = None

    class Config:
        from_attributes = True

class InstitutionUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=255)
    address: Optional[str] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=50)
    email: Optional[str] = Field(None, max_length=100)
    website: Optional[str] = Field(None, max_length=100)

    class Config:
        from_attributes = True