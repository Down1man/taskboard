from .models import models
from .schemas import schemas
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import crud, auth
from .database import engine, Base, get_db
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta

router = APIRouter()

@router.post("/lists/{list_id}/tasks", response_model=schemas.TaskOut)
def create_task(list_id: int, task: schemas.TaskCreate, current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    lst = db.query(models.List).filter(models.List.id==list_id).first()
    if not lst or lst.board.owner_id != current_user.id:
        raise HTTPException(status_code=404, detail="List not found")
    return crud.create_task(db, lst, task)