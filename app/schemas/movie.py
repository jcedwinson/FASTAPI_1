from pydantic import BaseModel
from typing import Optional

class MovieBase(BaseModel):
    name: str
    director: str
    year: int
    genre: str

class MovieUpdate(BaseModel):
    name: Optional[str] = None
    director: Optional[str] = None
    year: Optional[int] = None
    genre: Optional[str] = None

class MovieResponse(MovieBase):
    id: int
    average_rating: float
    class Config:
        from_attributes = True
        
