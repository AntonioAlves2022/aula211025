from fastapi import FastAPI, Depends, HTTPException, status, Query
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from api.database import init_db, get_session
from api import crud,models, auth

app = FastAPI(title="API Rest V 1.0.0")
# CORS = Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


async def lifespan(app: FastAPI):
    init_db()
    yield

# Rotas de autenticação
@app.post("/api/register", response_model=models.UserRead)
def register(user_in:models.UserCreate, session:Session = Depends(get_session)):
    db_user = crud.get_user_by_username(session,user_in.username)
    if db_user:
        raise HTTPException(status_code=400,detail="Usuário já existe")
    return crud.create_user(session,user_in)

@app.post("/api/token")
def login(form_data: OAuth2PasswordRequestForm = Depends(),session:Session = Depends(get_session)):
    user = auth.authenticate_user(session,form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Usuario ou senha inválidos")
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

# Rotas dos hábitos
@app.get("/api/habits", response_model=List[models.Habit])
def list_habits(
        offset =  0,
        limit = 20,
        active = None,
        session:Session = Depends(get_session),
        current_user: models.User = Depends(auth.get_current_user)
):
    return crud.get_habits_for_user(session,current_user.id,offset,limit,active)


@app.get("/api/habits/{habit_id}", response_model=models.HabitRead)
def read_habit(
        habit_id:int,
        session:Session = Depends(get_session),
        current_user: models.User = Depends(auth.get_current_user)
):
    habit = crud.get_habit(session,habit_id, current_user.id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habito não encontrado")
    return habit

@app.patch("/api/habits/update/{habit_id}", response_model=models.HabitRead)
def update_habit(
        habit_id:int,
        habit_in:models.HabitUpdate,
        session:Session = Depends(get_session),
        current_user: models.User = Depends(auth.get_current_user)
):
    habit = crud.update_habit(session,habit_id,habit_in, current_user.id)
    if not habit:
        raise HTTPException(status_code=404, detail="Hábito não encontrado")
    return habit

@app.delete("/api/habits/delete/{habit_id}")
def delete_habit(
    habit_id:int,
    session:Session = Depends(get_session),
    current_user: models.User = Depends(auth.get_current_user)
):
    success = crud.delete_habit(session,habit_id,current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="Hábito não encontrado")
    return {"detail": "Habito excluido com sucesso"}