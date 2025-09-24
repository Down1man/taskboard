from .schemas import schemas
from sqlalchemy.orm import Session
from .models import models
from ..auth import get_password_hash, verify_password
from fastapi import HTTPException, status
from datetime import datetime

def create_user(db: Session, user: schemas.UserCreate):
    hashed = get_password_hash(user.password)
    db_user = models.User(email=user.email, hashed_password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(models.User).filter(models.User.email==email).first()
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user

# Boards
def create_board(db: Session, owner: models.User, board: schemas.BoardCreate):
    b = models.Board(title=board.title, owner=owner)
    db.add(b)
    db.commit()
    db.refresh(b)
    return b

def get_boards(db: Session, owner: models.User):
    return db.query(models.Board).filter(models.Board.owner_id==owner.id).all()

def get_board(db: Session, owner: models.User, board_id: int):
    b = db.query(models.Board).filter(models.Board.id==board_id, models.Board.owner_id==owner.id).first()
    if not b:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Board not found")
    return b

# Lists
def create_list(db: Session, board: models.Board, lst: schemas.ListCreate):
    l = models.List(title=lst.title, board=board)
    db.add(l)
    db.commit()
    db.refresh(l)
    return l

# Tasks
def create_task(db: Session, lst: models.List, task: schemas.TaskCreate):
    t = models.Task(title=task.title, description=task.description or "", done=task.done or False, due_date=task.due_date, list=lst)
    db.add(t)
    db.commit()
    db.refresh(t)
    return t
