from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = ""
    done: Optional[bool] = False
    due_date: Optional[datetime] = None

class TaskCreate(TaskBase):
    pass

class TaskOut(TaskBase):
    id: int
    class Config:
        orm_mode = True

class ListBase(BaseModel):
    title: str

class ListCreate(ListBase):
    pass

class ListOut(ListBase):
    id: int
    tasks: List[TaskOut] = []
    class Config:
        orm_mode = True

class BoardBase(BaseModel):
    title: str

class BoardCreate(BoardBase):
    pass

class BoardOut(BoardBase):
    id: int
    lists: List[ListOut] = []
    class Config:
        orm_mode = True
