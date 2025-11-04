from sqlalchemy.orm import Session
from .. import models
from app.schemas.movie import MovieBase, MovieUpdate

# -------------------- CREATE --------------------
def create_movie(db: Session, movie: MovieBase):
    db_movie = models.Movie(**movie.dict())
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie

# -------------------- READ --------------------
def get_movie_by_name(db: Session, name: str):
    return db.query(models.Movie).filter(models.Movie.name == name).first()

def list_movies(db: Session):
    return db.query(models.Movie).all()

def list_movies_by_rating(db: Session):
    return db.query(models.Movie).order_by(models.Movie.average_rating.desc()).all()

# -------------------- UPDATE --------------------
def update_movie(db: Session, db_movie: models.Movie, movie_update: MovieUpdate):
    for key, value in movie_update.dict(exclude_unset=True).items():
        setattr(db_movie, key, value)
    db.commit()
    db.refresh(db_movie)
    return db_movie

# -------------------- DELETE --------------------
def delete_movie(db: Session, db_movie: models.Movie):
    db.delete(db_movie)
    db.commit()
