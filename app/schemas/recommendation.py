from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime
from typing import Optional
from app import models

# Base schema with common fields
class RecommendationBase(BaseModel):
    applicationID: int
    recommendationDate: Optional[datetime] = None
    drug1Id: Optional[int] = None
    drug2Id: Optional[int] = None
    drug3Id: Optional[int] = None
    drug4Id: Optional[int] = None
    drug5Id: Optional[int] = None
    other: Optional[str] = None
    notes: Optional[str] = None
    vLDateAfterRecommendation: Optional[datetime] = None
    vLResults: Optional[str] = None
    createdBy: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

# Schema for creating a new recommendation
class RecommendationCreate(RecommendationBase):
    model_config = ConfigDict(populate_by_name=True)

# Schema for updating a recommendation
class RecommendationUpdate(BaseModel):
    applicationID: Optional[int] = None
    recommendationDate: Optional[datetime] = None
    drug1Id: Optional[int] = None
    drug2Id: Optional[int] = None
    drug3Id: Optional[int] = None
    drug4Id: Optional[int] = None
    drug5Id: Optional[int] = None
    other: Optional[str] = None
    notes: Optional[str] = None
    vLDateAfterRecommendation: Optional[datetime] = None
    vLResults: Optional[str] = None
    createdBy: Optional[str] = None

    model_config = ConfigDict(populate_by_name=True)

# Schema for response (includes all fields)
class RecommendationResponse(RecommendationBase):
    id: int = Field(...,)

    model_config = ConfigDict(populate_by_name=True)
    
# Schema for listing recommendations (minimal fields)
class RecommendationList(BaseModel):
    id: int = Field(...)
    applicationID: int = Field(...)

    model_config = ConfigDict(populate_by_name=True)

# Schema for detailed view of recommendation
class RecommendationDetail(RecommendationBase):
    id: int = Field(...,)

    model_config = ConfigDict(populate_by_name=True)



