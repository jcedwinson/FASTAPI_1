from fastapi import FastAPI
from . import models
from .database import engine
from .auth_routes import auth_router
from .user_routes import user_router
from .movie_routes import movie_router
from .rating_routes import rating_router

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

# include routers
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(movie_router)
app.include_router(rating_router)
