from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import date
from typing import Optional
from app import models

# Base schema with common fields
class AdherenceQuestionBase(BaseModel):
    patientId: Optional[int] = Field(None, ge=0)
    lastMonthMissedDose: Optional[int] = Field(None, ge=0)
    lastWeekMissedDose: Optional[int] = Field(None, ge=0)
    adherenceLastSession: Optional[int] = Field(None, ge=0)
    lastDateOfSession: Optional[date] = Field(None)
    outcome: Optional[int] = Field(None, ge=0)
    hivDisclosure: Optional[int] = Field(None, ge=0)
    swallowTabs: Optional[int] = Field(None, ge=0)
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

# Schema for creating a new adherence question record
class AdherenceQuestionCreate(AdherenceQuestionBase):
    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for updating an adherence question record
class AdherenceQuestionUpdate(BaseModel):
    patientId: Optional[int] = Field(None, ge=0)
    lastMonthMissedDose: Optional[int] = Field(None, ge=0)
    lastWeekMissedDose: Optional[int] = Field(None, ge=0)
    adherenceLastSession: Optional[int] = Field(None, ge=0)
    lastDateOfSession: Optional[date] = Field(None)
    outcome: Optional[int] = Field(None, ge=0)
    hivDisclosure: Optional[int] = Field(None, ge=0)
    swallowTabs: Optional[int] = Field(None, ge=0)
    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for response (includes all fields)
class AdherenceQuestionResponse(AdherenceQuestionBase):
    id: int = Field(...,)
    model_config = ConfigDict(
        populate_by_name=True
    )
# Schema for listing adherence question records (minimal fields)
class AdherenceQuestionList(BaseModel):
    id: int = Field(...)
    patientId: Optional[int] = Field(None, ge=0)
    model_config = ConfigDict(
        populate_by_name=True
    )

    
