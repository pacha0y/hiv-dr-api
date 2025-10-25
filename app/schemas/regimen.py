from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime
from typing import Optional
from app import models

# Base schema with common fields
class RegimenBase(BaseModel):
    regimenName: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = Field(None, max_length=255)
    program: Optional[str] = Field(None, max_length=255)
    dateCreated: Optional[datetime] = Field(None)

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

# Schema for creating a new regimen
class RegimenCreate(RegimenBase):
    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for response (includes all fields)
class RegimenResponse(RegimenBase):
    id: int = Field(...,)

    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for updating a regimen
class RegimenUpdate(BaseModel):
    regimenName: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = Field(None, max_length=255)
    program: Optional[str] = Field(None, max_length=255)
    updatedAt: Optional[datetime] = Field(None)
    updatedBy: Optional[int] = Field(None, ge=0)
    voided: Optional[int] = Field(None, ge=0)
    voidedBy: Optional[int] = Field(None, ge=0)
    voidedAt: Optional[datetime] = Field(None)
    voidReason: Optional[str] = Field(None, max_length=255)

    model_config = ConfigDict(
        populate_by_name=True
    )

