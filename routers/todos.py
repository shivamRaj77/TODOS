from fastapi import APIRouter, Depends, HTTPException, Path, status
from models import Todos
from database import SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field

router = APIRouter(
    prefix='/todos',
    tags=['todos']
)

def get_db():
    db = SessionLocal()
    try:
        yield db
        # only the code prior to and including the yield statement is executed before sending a response
    # code following the yield statement is executed after the response has been delivered.
    finally:
        db.close()
    # This makes FastAPI quicker because we can fetch information from a database, 
    # return it to the client and close off the connection afterwards.

db_dependency = Annotated[Session, Depends(get_db)]
# Depends(): A way to declare things that are required for the routerlication/function
# to work by injecting the dependencies

class TodoRequest(BaseModel):
    # we dont want user to pass ID, we want ID in the database to auto increment
    title: str = Field(min_length=2)
    description: str = Field(min_length=2, max_length=100)
    priority: int = Field(gt=0, lt=6)
    complete: bool


@router.get("/", status_code=status.HTTP_200_OK)
async def read_all(db: db_dependency):
    return db.query(Todos).all()


@router.get("/todo/{todo_id}", status_code=status.HTTP_200_OK)
async def read_todo(db: db_dependency, todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id==todo_id).first()
    if todo_model is not None:
        return todo_model
    raise HTTPException(status_code=404, detail="ID NOT FOUND!")



@router.post("/todo", status_code=status.HTTP_201_CREATED)
async def create_todo(db: db_dependency, new_todo: TodoRequest):
    todo_model = Todos(**new_todo.model_dump())
    db.add(todo_model)
    db.commit()
    return todo_model


@router.put("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_todo(db: db_dependency, updated_todo: TodoRequest, todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id==todo_id).first()
    if todo_model is None: 
        raise HTTPException(status_code=404, detail="ID NOT FOUND!")
    
    todo_model.title = updated_todo.title
    todo_model.description = updated_todo.description
    todo_model.priority = updated_todo.priority
    todo_model.complete = updated_todo.complete

    db.commit()


@router.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(db: db_dependency, todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id==todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="ID NOT FOUND!")
    db.query(Todos).filter(Todos.id==todo_id).delete()
    db.commit()