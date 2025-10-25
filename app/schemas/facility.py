from pydantic import BaseModel, Field, field_validator, ConfigDict
from typing import Optional, Any
import re

from app.schemas.district import DistrictResponse

# Base schema with common fields
class FacilityBase(BaseModel):
    code: Optional[str] = Field(None, max_length=255)
    name: str
    facilityNameShort: str
    ownership: str
    type: Optional[str] = Field(None, max_length=255)
    status: Optional[str] = Field(None, max_length=255)
    zone: Optional[str] = Field(None, max_length=255)
    districtId: int
    dateOpened: Optional[str] = Field(None, max_length=255)
    latitude: Optional[str] = Field(None, max_length=255)
    longitude: Optional[str] = Field(None, max_length=255)

    # Pydantic V2 style field validators
    @field_validator('latitude')
    @classmethod
    def validate_latitude(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            if not re.match(r'^-?\d+(\.\d+)?$', v):
                raise ValueError('Invalid latitude format')
        return v

    @field_validator('longitude')
    @classmethod
    def validate_longitude(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            if not re.match(r'^-?\d+(\.\d+)?$', v):
                raise ValueError('Invalid longitude format')
        return v

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

# Schema for creating a new facility
class FacilityCreate(FacilityBase):
    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for updating a facility
class FacilityUpdate(BaseModel):
    code: Optional[str] = Field(None, max_length=255)
    name: Optional[str] = Field(None, max_length=255)
    facilityNameShort: Optional[str] = Field(None, max_length=255)
    ownership: Optional[str] = Field(None, max_length=255)
    type: Optional[str] = Field(None, max_length=255)
    status: Optional[str] = Field(None, max_length=255)
    zone: Optional[str] = Field(None, max_length=255)
    districtId: Optional[int] = Field(None)
    dateOpened: Optional[str] = Field(None, max_length=255)
    latitude: Optional[str] = Field(None, max_length=255)
    longitude: Optional[str] = Field(None, max_length=255)

    class Config:
        populate_by_name = True

# Schema for response (includes all fields)
class FacilityResponse(FacilityBase):
    id: int
    name: str
    districtId: int | None = None
    district: Optional[DistrictResponse] = None
    class Config:
        populate_by_name = True

# Schema for listing facilities (minimal fields)
class FacilityList(BaseModel):
    id: Optional[int] = Field(None)
    code: Optional[str] = Field(None)
    name: Optional[str] = Field(None)
    facilityNameShort: Optional[str] = Field(None)

    class Config:
        from_attributes = True
        populate_by_name = True

# Schema for facility with geolocation data
class FacilityWithGeo(BaseModel):
    id: Optional[int] = Field(None)
    code: Optional[str] = Field(None)
    name: Optional[str] = Field(None)
    latitude: Optional[str] = Field(None)
    longitude: Optional[str] = Field(None)
    district: Optional[str] = Field(None)

    class Config:
        from_attributes = True
        populate_by_name = True