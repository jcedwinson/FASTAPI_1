from sqlalchemy.orm import Session
from app import models

def get_recommendations_logic(db: Session):
    # Example: return top-rated movies
    return (
        db.query(models.Movie)
        .order_by(models.Movie.average_rating.desc())
        .limit(5)
        .all()
    )
