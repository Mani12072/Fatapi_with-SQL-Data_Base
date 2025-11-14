from sqlmodel import SQLModel, Field
from typing import Optional
from uuid import uuid4
from datetime import datetime
import pytz  # or use zoneinfo in Python 3.9+

IST = pytz.timezone("Asia/Kolkata")  # Indian Standard Time

class Users(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid4()), primary_key=True, index=True)
    name: str
    email: str
    mobile_no: int
    age: int
    gender: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(IST))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(IST))
