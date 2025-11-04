from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import models
from .database import get_db
from .schemas.movie import MovieBase, MovieUpdate, MovieResponse
from typing import List

movie_router = APIRouter(tags=["Movies"])

@movie_router.post("/movies/", response_model=MovieResponse, status_code=status.HTTP_201_CREATED)
def create_movie(movie: MovieBase, db: Session = Depends(get_db)):
    db_movie = models.Movie(**movie.model_dump())
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return MovieResponse.model_validate(db_movie)

@movie_router.get("/movies/{movie_name}", response_model=MovieResponse)
def read_movie(movie_name: str, db: Session = Depends(get_db)):
    movie = db.query(models.Movie).filter(models.Movie.name == movie_name).first()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return MovieResponse.model_validate(movie)

@movie_router.get("/movies/", response_model=List[MovieResponse])
def list_movies(db: Session = Depends(get_db)):
    movies = db.query(models.Movie).all()
    return [MovieResponse.model_validate(m) for m in movies]

@movie_router.put("/movies/{movie_name}", response_model=MovieResponse)
def update_movie(movie_name: str, movie: MovieUpdate, db: Session = Depends(get_db)):
    db_movie = db.query(models.Movie).filter(models.Movie.name == movie_name).first()
    if not db_movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    for key, value in movie.model_dump(exclude_unset=True).items():
        setattr(db_movie, key, value)
    db.commit()
    db.refresh(db_movie)
    return MovieResponse.model_validate(db_movie)

@movie_router.delete("/movies/{movie_name}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(movie_name: str, db: Session = Depends(get_db)):
    db_movie = db.query(models.Movie).filter(models.Movie.name == movie_name).first()
    if not db_movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    db.delete(db_movie)
    db.commit()
    return {"detail": "Movie deleted successfully"}
