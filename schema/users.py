from pydantic import BaseModel,EmailStr
from typing import Optional


class UserCreate(BaseModel):
    name:str
    email:EmailStr
    mobile_no:int
    age:int
    gender:str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    mobile_no: Optional[int] = None
    age: Optional[int] = None
    gender: Optional[str] = None


