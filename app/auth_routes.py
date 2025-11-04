from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from . import models
from .database import get_db
from .utils import verify_password, create_access_token

# ---------------- Pydantic model ----------------
class LoginRequest(BaseModel):
    email: str
    password: str

auth_router = APIRouter(tags=["Auth"])

@auth_router.post("/token/", response_model=dict)
def login_for_access_token(login_data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == login_data.email).first()
    if not user or not verify_password(login_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}
