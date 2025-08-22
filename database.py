from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# This URL is going to be used to be able to create a location of the database on our FastAPI application. 
SQLALCHEMY_DATABASE_URL = "sqlite:///./todosapp.db"
# contain two tables todos and users

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()