from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import date
from typing import Optional
from app import models

# Base schema with common fields
class TBHistoryBase(BaseModel):
    patientId: Optional[int] = Field(None)
    tbRegimen: Optional[int] = Field(None, ge=0)
    startDate: Optional[date] = Field(None)
    endDate: Optional[date] = Field(None)
    artRegimen: Optional[int] = Field(None, ge=0)
    additionalDrug: Optional[int] = Field(None, ge=0)

    # Validator to ensure endDate is after startDate if both exist
    @field_validator('endDate')
    def validate_end_date(cls, v, info):
        start_date = info.data.get('startDate')
        if v is not None and start_date is not None:
            if v < start_date:
                raise ValueError('endDate cannot be before startDate')
        return v

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

# Schema for creating a new treatment history
class TBHistoryCreate(TBHistoryBase):
    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for updating a treatment history
class TBHistoryUpdate(BaseModel):
    patientId: Optional[int] = Field(None, max_length=255)
    tbRegimen: Optional[int] = Field(None, ge=0)
    startDate: Optional[date] = Field(None)
    endDate: Optional[date] = Field(None)
    artRegimen: Optional[int] = Field(None, ge=0)
    additionalDrug: Optional[int] = Field(None, ge=0)

    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for response (includes all fields)
class TBHistoryResponse(TBHistoryBase):
    id: int = Field(...,)

    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for listing treatment histories (minimal fields)
class TBHistoryList(BaseModel):
    patientId: Optional[int] = Field(None, max_length=255)
    tbRegimen: Optional[int] = Field(None, ge=0)
    startDate: Optional[date] = Field(None)
    endDate: Optional[date] = Field(None)
    artRegimen: Optional[int] = Field(None, ge=0)
    additionalDrug: Optional[int] = Field(None, ge=0)

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

# Schema for treatment history with drug details (if you have a drug table)
# class TreatmentHistoryWithDrugs(models.TreatmentHistory):
#     drug1Name: Optional[int] = None
#     drug2Name: Optional[int] = None
#     drug3Name: Optional[int] = None

#     model_config = ConfigDict(
#         from_attributes=True,
#         populate_by_name=True
#     )