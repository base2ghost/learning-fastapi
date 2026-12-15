"""Endpoints and in-memory data for the Todo API."""

from __future__ import annotations
from fastapi import APIRouter, HTTPException, Query, status

# NOTE: I tried this and it didn't work, I'll probably retry it again someday.
# from pydantic import BaseModel, Field


router = APIRouter()


# NOTE: I tried this and it didn't work, I'll probably retry it again someday.
# class Todo(BaseModel):
#     """The fields required to create and represent a todo item."""

#     name: str = Field(min_length=1)
#     desc: str = Field(min_length=1)


# Create Todo class
class Todo:

    def __init__(self, name: str = '', desc: str = '') -> None:
        self.set(name, desc)

    def __str__(self) -> str:
        return str(self.json())
    
    def set(self, name: str, desc: str) -> None:
        self.name = name
        self.desc = desc

    def get(self) -> dict:
        return self.json()

    # returns a json format of the object
    def json(self) -> dict[str, str]:
        return {
            'name': self.name,
            'desc': self.desc
        }


# Create todo list
todo_list: list[Todo] = [
    Todo('Sports', 'Go to gym'),
    Todo('Read', 'Read 10 pages'),
    Todo('Shop', 'Go shopping'),
    Todo('Study', 'Study for exam'),
    Todo('Meditate', 'Meditate 20 mintues')
]


# Routes
# ------

# Just for fun!
@router.get('/')
def index(): # Homepage
    json: dict[str, str] = {
        'message': 'Hello World!'
    }
    return json


@router.get('/todos/{todo_id}')
def get_todo(todo_id: int):
    """Return one todo using a 1-based ID."""
    return {"result": _get_todo(todo_id).json()}


@router.get('/todos')
def get_todos(until: int | None = Query(default=None, ge=0)): # NOTE: DO NOT DO THIS " -> list[Todo]"
    """Return all todos, or the first `until` todos."""

    todos = todo_list if until is None else todo_list[:until]
    return [todo.json() for todo in todos]


@router.post('/todos', status_code=status.HTTP_201_CREATED)
def create_todo(todo: dict[str, str]):
    """Creates new `Todo` objects and adds them to the `todo_list`"""

    name, desc = _parse_todo(todo)
    new_todo = Todo(name=name, desc=desc)
    todo_list.append(new_todo)
    return new_todo


@router.put('/todos/{todo_id}', status_code=status.HTTP_201_CREATED)
def update_todo(todo_id: int, new_todo: dict[str, str]):
    """Updates an existing `Todo` object based on the given `todo_id` int and `new_todo` json"""
    
    todo = _get_todo(todo_id)
    name, desc = _parse_todo(new_todo)
    todo.set(name, desc)
    return todo


@router.delete('/todos/{todo_id}', status_code=status.HTTP_201_CREATED)
def delete_todo(todo_id: int):
    """Updates an existing `Todo` object based on the given `todo_id` int and `new_todo` json"""
    
    _get_todo(todo_id)
    return todo_list.pop(todo_id-1)


# Helpers (all of the helper functions' names start with an '_')
# -------

def _get_todo(todo_id: int) -> Todo:
    todo_id-=1
    if todo_id not in range(len(todo_list)):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail = f"Invalid 'todo_id' was given: {todo_id+1}",
        )
    return todo_list[todo_id]

def _parse_todo(todo_dict: dict[str, str]) -> tuple[str, str]:
    name, desc = todo_dict.get('name'), todo_dict.get('desc')
    if not (name and desc):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail={
                'msg': f"Invalid 'todo' dictionary was given: {todo_dict}",
                'hint': "'todo' dictionary example: {'name': 'Name', 'desc': 'Description'}"
            }
        )
    return name, desc