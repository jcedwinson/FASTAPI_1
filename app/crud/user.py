from sqlalchemy.orm import Session
from .. import models
from app.schemas.user import UserCreate, UserUpdate
from app.auth import get_password_hash

# -------------------- CREATE --------------------
def create_user(db: Session, user: UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        **user.dict(exclude={"password"}),
        password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# -------------------- READ --------------------
def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

# -------------------- UPDATE --------------------
def update_user(db: Session, db_user: models.User, user_update: UserUpdate):
    for key, value in user_update.dict(exclude_unset=True).items():
        if key == "password" and value:
            setattr(db_user, key, get_password_hash(value))
        elif value is not None:
            setattr(db_user, key, value)
    db.commit()
    db.refresh(db_user)
    return db_user

# -------------------- DELETE --------------------
def delete_user(db: Session, db_user: models.User):
    db.delete(db_user)
    db.commit()
