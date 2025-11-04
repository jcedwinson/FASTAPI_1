from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models
from app.database import get_db
from app.schemas.rating import RatingBase, RatingResponse
from app.auth import get_current_user   

router = APIRouter(tags=["Ratings"])

@router.post("/ratings/", response_model=RatingResponse, status_code=status.HTTP_201_CREATED)
def create_rating(rating: RatingBase, 
                  current_user: models.User = Depends(get_current_user), 
                  db: Session = Depends(get_db)):

    # find movie by name
    movie = db.query(models.Movie).filter(models.Movie.name == rating.movie_name).first()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    # create rating
    db_rating = models.Rating(
        user_name=current_user.name,
        movie_name=rating.movie_name,
        rating=rating.rating,
        feedback=rating.feedback
    )
    db.add(db_rating)
    db.commit()
    db.refresh(db_rating)

    # update movie average rating
    ratings = db.query(models.Rating).filter(models.Rating.movie_id == movie.id).all()
    movie.average_rating = round(sum(r.rating for r in ratings) / len(ratings), 2)
    db.commit()
    db.refresh(movie)

    return db_rating
