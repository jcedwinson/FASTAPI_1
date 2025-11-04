from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.crud.recommendation import get_recommendations_logic
from . import models
from .database import get_db
from .schemas.rating import RatingBase, RatingResponse
from .schemas.movie import MovieResponse
from .auth import get_current_user

rating_router = APIRouter(tags=["Ratings"])

# -------------------- CREATE RATING --------------------
@rating_router.post("/ratings/", response_model=RatingResponse, status_code=status.HTTP_201_CREATED)
def create_rating(
    rating: RatingBase,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Find movie by name
    movie = db.query(models.Movie).filter(models.Movie.name == rating.movie_name).first()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    # ✅ Use the correct model name
    db_rating = models.Rating(
        user_id=current_user.id,
        movie_id=movie.id,
        user_name=current_user.name,
        movie_name=rating.movie_name,
        rating=rating.rating,
        feedback=rating.feedback
    )

    db.add(db_rating)
    db.commit()
    db.refresh(db_rating)

    # Update movie average rating
    all_ratings = db.query(models.Rating).filter(models.Rating.movie_id == movie.id).all()
    movie.average_rating = round(sum(r.rating for r in all_ratings) / len(all_ratings), 2)
    db.commit()
    db.refresh(movie)

    # Return response with names instead of IDs
    return RatingResponse(
        id=db_rating.id,
        user_name=current_user.name,
        movie_name=movie.name,
        rating=db_rating.rating,
        feedback=db_rating.feedback
    )


# -------------------- GET RECOMMENDATIONS --------------------
@rating_router.get("/recommendations/", response_model=List[MovieResponse])
def get_recommendations(db: Session = Depends(get_db)):
    movies = get_recommendations_logic(db)
    # Convert SQLAlchemy Movie objects to Pydantic MovieResponse
    return [MovieResponse.model_validate(m) for m in movies]
