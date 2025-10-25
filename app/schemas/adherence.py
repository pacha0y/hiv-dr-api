from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import date
from typing import Optional
from app import models

# Base schema with common fields
class AdherenceBase(BaseModel):
    patientId: Optional[int] = Field(None, ge=0)
    scheduledVisitDate: Optional[date] = Field(None)
    actualVisitDate: Optional[date] = Field(None)
    doseMissed: Optional[int] = Field(None, ge=0)
    adherenceChallenges: Optional[str] = Field(None, max_length=100)

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

# Schema for creating a new adherence record
class AdherenceCreate(AdherenceBase):
    model_config = ConfigDict(
        populate_by_name=True
    )
# Schema for updating an adherence record
class AdherenceUpdate(BaseModel):
    scheduledVisitDate: Optional[date] = Field(None)
    actualVisitDate: Optional[date] = Field(None)
    doseMissed: Optional[int] = Field(None, ge=0)
    adherenceChallenges: Optional[str] = Field(None, max_length=100)

    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for response (includes all fields)
class AdherenceResponse(AdherenceBase):
    id: int = Field(...,)

    model_config = ConfigDict(
        populate_by_name=True
    )
# Schema for listing adherence records (minimal fields)
class AdherenceList(BaseModel):
    id: int = Field(...)
    patientId: Optional[int] = Field(None, ge=0)

    model_config = ConfigDict(
        populate_by_name=True
    )  
