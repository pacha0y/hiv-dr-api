from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field
from app.schemas.person import PersonResponse
from app.schemas.role import RoleResponse

class UserBase(BaseModel):
    email: EmailStr
    personId: int
    is_active: bool = True
    
class UserCreate(UserBase):
    password: str
    role_ids: List[int] = [1]

class UserResponse(UserBase):
    id: int
    person: Optional[PersonResponse] = None
    roles: List[RoleResponse] = Field(default_factory=list)

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
