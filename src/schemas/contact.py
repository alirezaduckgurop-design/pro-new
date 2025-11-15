#نویسنده:علیرضا قادری 
#پروژه:دفترچه تلفن

from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime

class ContactBase(BaseModel):
    first_name: str = Field(..., min_length=1)
    last_name: Optional[str] = None
    phone_number: str = Field(..., pattern=r"^\+?\d{7,15}$")
    email: Optional[EmailStr] = None
    address: Optional[str] = None

class ContactCreate(ContactBase):
    pass

class ContactUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone_number: Optional[str] = Field(None, pattern=r"^\+?\d{7,15}$")
    email: Optional[EmailStr] = None
    address: Optional[str] = None

class ContactOut(ContactBase):
    contact_uuid: str
    created_at: datetime

    class Config:
        from_attributes = True