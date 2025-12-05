from pydantic import BaseModel
from typing import Optional

class YourPakageBase(BaseModel):
    id: Optional[int]
    name: str
    value: float
    date: str

class YourPakageCreate(YourPakageBase):
    pass

class YourPakageUpdate(YourPakageBase):
    pass

class YourPakage(YourPakageBase):
    id: int

    class Config:
        orm_mode = True