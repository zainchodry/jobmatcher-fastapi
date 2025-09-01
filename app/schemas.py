from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime



class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str
    role:str



class UserOut(BaseModel):
    id:int
    username:str
    email:EmailStr
    role:str
    created_at:datetime


    class Config:
        orm_mode = True




class Token(BaseModel):
    access_token:str
    token_type:str = "bearer"






class JobCreate(BaseModel):
    title: str
    description: str
    requirements: Optional[str]
    location: Optional[str]
    salary: Optional[str]



class JobOut(BaseModel):
    id: int
    title: str
    description: str
    requirements: Optional[str]
    location: Optional[str]
    salary: Optional[str]
    owner: UserOut

    class Config:
        orm_mode = True



class ApplicationCreate(BaseModel):
    job_id: int



class ApplicationOut(BaseModel):
    id: int
    job: JobOut
    status: str
    created_at: datetime

    class Config:
        orm_mode = True