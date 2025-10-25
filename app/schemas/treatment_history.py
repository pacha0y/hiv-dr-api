from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import date
from typing import Optional
from app import models

# Base schema with common fields
class TreatmentHistoryBase(BaseModel):
    patientId: Optional[int] = Field(None)
    drug1Id: Optional[int] = Field(None, ge=0)
    drug2Id: Optional[int] = Field(None, ge=0)
    drug3Id: Optional[int] = Field(None, ge=0)
    startDate: Optional[date] = Field(None)
    endDate: Optional[date] = Field(None)
    reasonForStopping: Optional[str] = Field(None, max_length=255)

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
class TreatmentHistoryCreate(TreatmentHistoryBase):
    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for updating a treatment history
class TreatmentHistoryUpdate(BaseModel):
    drug1Id: Optional[int] = Field(None, ge=0)
    drug2Id: Optional[int] = Field(None, ge=0)
    drug3Id: Optional[int] = Field(None, ge=0)
    startDate: Optional[date] = Field(None)
    endDate: Optional[date] = Field(None)
    reasonForStopping: Optional[str] = Field(None, max_length=255)

    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for response (includes all fields)
class TreatmentHistoryResponse(TreatmentHistoryBase):
    treatmentId: int = Field(...,)

    model_config = ConfigDict(
        populate_by_name=True
    )

# Schema for listing treatment histories (minimal fields)
class TreatmentHistoryList(BaseModel):
    treatmentId: int = Field(...)
    applicationId: Optional[str] = Field(None)
    startDate: Optional[date] = Field(None)
    endDate: Optional[date] = Field(None)
    reasonForStopping: Optional[str] = Field(None)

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