from pydantic import BaseModel, EmailStr, Field
from typing import Annotated, Optional

# ---------- User Base ----------
class UserBase(BaseModel):
    name: str
    email: EmailStr
    age: int
    address: str
    city: str

# ---------- User Create ----------
class UserCreate(UserBase):
    password: Annotated[str, Field(min_length=6, max_length=72)]

# ---------- User Update ----------
class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    age: Optional[int] = None
    address: Optional[str] = None
    city: Optional[str] = None
    password: Optional[Annotated[str, Field(min_length=6, max_length=72)]] = None

# ---------- User Response ----------
class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True  # Pydantic v2 replacement for orm_mode
