from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

# -------------------- USER --------------------
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    password = Column(String(255), nullable=False)
    age = Column(Integer, nullable=False)
    address = Column(String(200))
    city = Column(String(100))

    ratings = relationship("Rating", back_populates="user")


# -------------------- MOVIE --------------------
class Movie(Base):
    __tablename__ = "movies"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    director = Column(String(100))
    year = Column(Integer)
    genre = Column(String(50))
    average_rating = Column(Float, default=0.0)

    ratings = relationship("Rating", back_populates="movie")


# -------------------- RATING --------------------
class Rating(Base):
    __tablename__ = "ratings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    movie_id = Column(Integer, ForeignKey("movies.id"), nullable=False)
    user_name = Column(String(255), nullable=False)  
    movie_name = Column(String(255), nullable=False) 
    rating = Column(Float, nullable=False)
    feedback = Column(String(255), nullable=True)


    # Relationships
    user = relationship("User", back_populates="ratings")
    movie = relationship("Movie", back_populates="ratings")
