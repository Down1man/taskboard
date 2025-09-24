from .models import models
from .schemas import schemas
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import crud, auth
from .database import engine, Base, get_db
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta

router = APIRouter()

@router.get("/boards", response_model=list[schemas.BoardOut])
def list_boards(current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    return crud.get_boards(db, current_user)

@router.post("/boards", response_model=schemas.BoardOut)
def create_board(board: schemas.BoardCreate, current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    return crud.create_board(db, current_user, board)

@router.post("/boards/{board_id}/lists", response_model=schemas.ListOut)
def create_list(board_id: int, lst: schemas.ListCreate, current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    board = crud.get_board(db, current_user, board_id)
    return crud.create_list(db, board, lst)