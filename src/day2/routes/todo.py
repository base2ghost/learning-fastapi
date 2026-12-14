from __future__ import annotations
from fastapi import APIRouter, HTTPException, Query

route = APIRouter()

# Create Todo class
class Todo:

    def __init__(self, name: str = '', desc: str = '') -> None:
        self.set(name, desc)

    def __str__(self) -> str:
        return str(self.json())
    
    def set(self, name, desc) -> None: # type: ignore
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

# Just for fun!
@route.get('/')
def index(): # Homepage
    json: dict[str, str] = {
        'message': 'Hello World!'
    }
    return json

# Create Endpoint "/todos/{todo_id}"
# This here returns a todo based on the given id(index)
@route.get('/todos/{todo_id}')
def get_todo(todo_id: int):
    """Return one todo using a 1-based ID."""

    todo_id-=1
    if todo_id not in range(len(todo_list)):
        raise HTTPException(
            status_code = 404,
            detail = f"Invalid 'todo_id' was given: {todo_id+1}",
        )
    
    return {"result": todo_list[todo_id - 1].json()}

# Create Endpoint "/todos/"
# This returns all todos
@route.get('/todos/')
def get_todos(until: int | None = Query(default=None, ge=0)): # NOTE: DO NOT DO THIS " -> list[Todo]"
    """Return all todos, or the first `until` todos."""

    todos = todo_list if until is None else todo_list[:until]
    return [todo.json() for todo in todos]