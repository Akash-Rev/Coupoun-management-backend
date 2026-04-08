from pydantic import BaseModel
from typing import Optional
from enum import Enum

class UserRoles(str, Enum):
    admin = "admin"
    user = "user"

class UserBase(BaseModel):
    name: str
    email: str
    ph_no: str
    is_active: bool = True

class UserRegister(UserBase):
    password: str

class UserInDB(UserBase):
    hashed_password: str
    role: UserRoles
    login_at: Optional[str] = None

class UserResponse(BaseModel):
    name: str
    email: str
    ph_no: str
    role: UserRoles

