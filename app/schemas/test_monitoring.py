from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import date
from typing import Optional

# Base schema with common fields
class TestMonitoringBase(BaseModel):
    patientId: Optional[int] = Field(None, ge=0)
    testTypeId: Optional[int] = Field(None, ge=0)
    testDate: Optional[date] = Field(None)
    result: Optional[str] = Field(None, max_length=50)

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

# Schema for creating a new test monitoring record
class TestMonitoringCreate(TestMonitoringBase):
    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for updating a test monitoring record
class TestMonitoringUpdate(BaseModel):
    patientId: Optional[int] = Field(None, ge=0)
    testTypeId: Optional[int] = Field(None, ge=0)
    testDate: Optional[date] = Field(None)
    result: Optional[str] = Field(None, max_length=50)

    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for response (includes all fields)
class TestMonitoringResponse(TestMonitoringBase):
    id: int = Field(...,)

    model_config = ConfigDict(
        populate_by_name=True
    )
    
# Schema for listing test monitoring records (minimal fields)
class TestMonitoringList(BaseModel):
    id: int = Field(...)
    patientId: Optional[int] = Field(None, ge=0)

    model_config = ConfigDict(
        populate_by_name=True
    )

