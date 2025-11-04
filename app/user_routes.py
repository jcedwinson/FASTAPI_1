from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models
from .database import get_db
from .schemas.user import UserResponse, UserUpdate
from .auth import get_current_user

user_router = APIRouter(tags=["Users"])

@user_router.get("/users/", response_model=UserResponse)
def read_current_user(current_user: models.User = Depends(get_current_user)):
    return current_user

@user_router.put("/users/", response_model=UserResponse)
def update_current_user(user_update: UserUpdate, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    for key, value in user_update.model_dump(exclude_unset=True).items():
        setattr(current_user, key, value)
    db.commit()
    db.refresh(current_user)
    return current_user
