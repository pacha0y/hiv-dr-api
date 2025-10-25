from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

# Shared properties
class RoleBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = Field(None, max_length=255)

# For creating
class RoleCreate(RoleBase):
    pass

# For updating
class RoleUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    description: Optional[str] = Field(None, max_length=255)
    retired: int
    retiredBy: Optional[int]
    retiredAt: Optional[datetime]
    retireReason: Optional[str]

# Response schema
class RoleResponse(RoleBase):
    id: int
    createdBy: Optional[int]
    createdAt: datetime
    updatedBy: Optional[int]
    updatedAt: Optional[datetime]
    retired: int
    retiredBy: Optional[int]
    retiredAt: Optional[datetime]
    retireReason: Optional[str]

    class Config:
        from_attributes = True
