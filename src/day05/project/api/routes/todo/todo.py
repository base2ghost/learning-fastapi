"""Endpoints and in-memory data for the Todo API."""


from fastapi import APIRouter, HTTPException, Query, status
from .classes import *


router = APIRouter()


# Create todo list
todo_list: List[Todo] = [
    Todo(
        # id=1,
        name='Sports',
        desc='Go to gym',
        priority=Priority.MEDIUM
    ),
    Todo(
        # id=2,
        name='Read',
        desc='Read 10 pages',
        priority=Priority.HIGH
    ),
    Todo(
        # id=3,
        name='Shop',
        desc='Go shopping',
        priority=Priority.LOW
    ),
    Todo(
        # id=4,
        name='Study',
        desc='Study for exam',
        priority=Priority.HIGH
    ),
    Todo(
        # id=5,
        name='Meditate',
        desc='Meditate 20 mintues',
        priority=Priority.MEDIUM
    )
]


# Routes
# ------


@router.get(
    '/todos/{todo_id}',
    response_model=Todo
)
def get_todo(todo_id: int):
    """Return one todo using a 1-based ID."""
    return _get_todo(todo_id)


@router.get(
    '/todos',
    response_model=List[Todo]
)
def get_todos(until: int | None = Query(default=None, ge=0)): # NOTE: DO NOT DO THIS " -> list[Todo]"
    """Return all todos, or the first `until` todos."""

    todos = todo_list if until is None else todo_list[:until]
    return [todo for todo in todos]


@router.post(
    '/todos',
    response_model=Todo,
    status_code=status.HTTP_201_CREATED
)
def create_todo(todo: TodoCreate):
    """Creates new `Todo` objects and adds them to the `todo_list`"""

    new_todo = Todo(
        name=todo.name,
        desc=todo.desc,
        priority=todo.priority,
        # id=len(todo_list)
    )
    todo_list.append(new_todo)
    return new_todo


@router.put(
    '/todos/{todo_id}',
    response_model=Todo,
    status_code=status.HTTP_201_CREATED
)
def update_todo(todo_id: int, new_todo: TodoUpdate):
    """Updates an existing `Todo` object based on the given `todo_id` int and `new_todo` json"""
    
    todo = _get_todo(todo_id)
    todo.set(new_todo)
    return todo


@router.delete(
    '/todos/{todo_id}',
    response_model=Todo,
    status_code=status.HTTP_201_CREATED
)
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