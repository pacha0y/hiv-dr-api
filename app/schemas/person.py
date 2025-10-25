from datetime import date, datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr

class PersonBase(BaseModel):
    title: Optional[str] = None
    first_name: str
    last_name: str
    institutionId: Optional[int] = None
    facilityId: Optional[int] = None
    position: Optional[str] = None
    email: EmailStr
    phone: Optional[str] = None
    is_active: bool = True
    is_lead: bool = False
   

class PersonCreate(PersonBase):
    pass

class PersonResponse(PersonBase):
    id: int

    class Config:
        from_attributes = True