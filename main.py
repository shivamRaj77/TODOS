from fastapi import FastAPI
import models
from database import engine
from routers import auth, todos

app = FastAPI()

models.Base.metadata.create_all(bind=engine)
# SQLAlchemy creates actual SQL tables with the exact names and columns defined in models.py

app.include_router(auth.router)
app.include_router(todos.router)