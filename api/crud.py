from typing import Optional, List
from sqlmodel import Session, select
from api.models import Habit, HabitCreate,HabitUpdate, User, UserCreate
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# CRUD do Usuario do App
def get_user_by_username(session:Session, user_in:UserCreate) -> Optional[User]:
    hashed = pwd_context.hash(user_in.password)
    user = User(username=user_in.username, hashed_password=hashed)
    session.add(user) # faz o insert
    session.commit() # confirma
    session.refresh(user) # atualiza
    return user

def verify_passowrd(plain_password:str, hashed_password:str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

# CRUD para os hábitos
def create_habit(session:Session, habit_in:HabitCreate, owner_id:int) -> HabitCreate:
    pass

