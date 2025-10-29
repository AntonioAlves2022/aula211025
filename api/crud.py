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

def create_user(session:Session, user_in:UserCreate) -> User:
    hashed = pwd_context.hash(user_in.password)
    db_user = User(username=user_in.username, hashed_password=hashed)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user


def verify_passowrd(plain_password:str, hashed_password:str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

# CRUD para os hábitos
def create_habit(session:Session, habit_in:HabitCreate, owner_id:int) -> HabitCreate:
    habit = Habit.model_validate(habit_in)
    habit.owner_id = owner_id
    session.add(habit)
    session.commit()
    session.refresh(habit)
    return habit

def get_habit(session:Session, habit_id:int)-> Optional[Habit]:
    return session.get(Habit, habit_id)

def get_habits_for_user(session:Session, owner_id:int, offset:int = 0, limit:int = 50, active:Optional[bool] = None)-> List[Habit]:
    q = select(Habit).where(Habit.owner_id==owner_id)
    if active is not None:
        q = q.where(Habit.is_active==active)
    q = q.offset(offset).limit(limit)
    return session.exec(q).all()

def update_habit(session:Session, habit_id:int, habit_in:HabitUpdate, owner_id:int)->Optional[Habit]:
    habit = session.get(Habit, habit_id)
    if not habit or habit.owner_id != owner_id:
        return None
    habit_data = habit_in.model_dump(exclude_unset=True)
    for key, value in habit_data.items():
        setattr(habit, key, value)
    from datetime import datetime
    habit.updated_at = datetime.now()
    session.add(habit)
    session.commit()
    session.refresh(habit)
    return habit

def delete_habit(session:Session, habit_id:int, owner_id)->bool:
    habit = session.get(Habit, habit_id)
    if not habit or habit.owner_id != owner_id:
        return False
    session.delete(habit)
    session.commit()
    return True

