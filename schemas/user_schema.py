from pydantic import BaseModel, EmailStr,Field
from typing import Literal
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=6, max_length=50)
    role:Literal['admin','user','vendor']='user'

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    token:str
