from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class CustomerCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    email: EmailStr = Field(..., max_length=100)
    phone: str = Field(..., min_length=7, max_length=50)

class CustomerUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=50)
    email: Optional[EmailStr] = Field(None, max_length=100)
    phone: Optional[str] = Field(None, min_length=7, max_length=50)

class CustomerResponse(CustomerCreate):
    id: int
