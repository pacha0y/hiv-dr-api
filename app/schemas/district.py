from datetime import date, datetime
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, EmailStr

from app.schemas.region import RegionResponse

class DistrictBase(BaseModel):
    name: str
    regionId: Optional[int] = None
    # createdAt: Optional[datetime] = None
    # createdBy: Optional[int] = None
    # updatedAt: Optional[datetime] = None
    # updatedBy: Optional[int] = None
    # voided: Optional[int] = None
    # voidedBy: Optional[int] = None
    # voidedAt: Optional[datetime] = None
    # voidReason: Optional[str] = None

class DistrictCreate(DistrictBase):
    name: str
    regionId: Optional[int] = None
    model_config = ConfigDict(
        populate_by_name=True
    )

class DistrictResponse(DistrictBase):
    id: int
    region: Optional[RegionResponse] = None
    createdAt: datetime | None = None

    class Config:
        from_attributes = True

class DistrictUpdate(BaseModel):
    name: Optional[str] = None
    regionId: Optional[int] = None
    voided: Optional[int] = None
    voidedBy: Optional[int] = None
    voidedAt: Optional[datetime] = None
    voidReason: Optional[str] = None

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

