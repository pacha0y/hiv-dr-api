from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime
from typing import Optional
from app import models

# Base schema with common fields
class RegionBase(BaseModel):
    name: str = Field(None, max_length=255)
    createdAt: datetime = Field(None)
    createdBy: int = Field(None)

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

# Schema for creating a new region
class RegionCreate(RegionBase):
    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for response (includes all fields)
class RegionResponse(RegionBase):
    id: int = Field(...,)

    model_config = ConfigDict(
        populate_by_name=True
    )

class RegionUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=255)
    updatedAt: Optional[datetime] = Field(None)
    updatedBy: Optional[int] = Field(None)
    voided: Optional[int] = Field(None)
    voidedBy: Optional[int] = Field(None)
    voidedAt: Optional[datetime] = Field(None)
    voidReason: Optional[str] = Field(None, max_length=255)

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

