from typing import Optional
from datetime import datetime
from enum import Enum
from sqlmodel import SQLModel,Relationship, Field
from typing import List

class Frequency(str, Enum):
    daily = "Diario"
    weekly = "Semanal"
    monthly = "Mensal"

class HabitBase(SQLModel):
    id:Optional[int]
    title:str
    descrition:Optional[str] = None
    frequency = Frequency.daily
    is_active:bool = True

class Habit(HabitBase, table=True):
    id:Optional[int] = Field(default=None, primary_key=True)
    owner_id:Optional[int] = Field(default=None, foreign_key="user.id")
    created_at:datetime = Field(default_factory=datetime.now())
    updated_at:Optional[datetime] = None
    streak: int = 0

class HabitCreate(HabitBase):
    pass

class HabitUpdate(HabitBase):
    title: Optional[str] = None
    descrition: Optional[str] = None
    frequency: Optional[Frequency] = None
    is_active: Optional[bool] = None
    streak: Optional[int] = None

class HabitRead(HabitBase):
    id:int
    owner_id:int
    created_at:datetime
    updated_at:Optional[datetime] = None
    streak:int

# Modelo do usuario para autenticação
class UserBase(SQLModel):
    username:str

class User(UserBase, table=True):
    id:Optional[int] = Field(default=None, primary_key=True)
    hashed_password:str
    is_active:bool = True

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id:int
    is_active:bool = True
