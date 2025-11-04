from pydantic import BaseModel, Field

class RatingBase(BaseModel):
    movie_name: str
    rating: float = Field(..., ge=1.0, le=5.0, description="Rating must be between 1.0 and 5.0")
    feedback: str

class RatingResponse(BaseModel):
    id: int
    user_name: str
    movie_name: str 
    rating: float
    feedback: str

    class Config:
        from_attributes = True
    
