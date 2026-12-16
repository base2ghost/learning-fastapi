from enum import IntEnum
from typing import List, Optional, Any
from pydantic import BaseModel, Field


class Priority(IntEnum):
    LOW = 3
    MEDIUM = 2
    HIGH = 1


class TodoUpdate(BaseModel):
    name: Optional[str] = Field(
        None,
        min_length=3,
        max_length=512,
        description='Name of the todo'
    )

    desc: Optional[str] = Field(
        None,
        description='Description of the todo'
    )

    priority: Optional[Priority] = Field(
        None,
        description='Priority of the todo'
    )


class TodoBase(BaseModel):
    name: str = Field(
        ...,
        min_length=3,
        max_length=512,
        description='Name of the todo'
    )

    desc: str = Field(
        ...,
        description='Description of the todo'
    )

    priority: Priority = Field(
        Priority.LOW,
        description='Priority of the todo'
    )

    def set(self, todo: TodoUpdate):
        self.name = self._get_valid(todo.name, self.name)
        self.desc = self._get_valid(todo.desc, self.desc)
        self.priority = self._get_valid(todo.priority, self.priority)
    
    @staticmethod
    def _get_valid(check: Any, fallback: Any):
        return check if check else fallback


class TodoCreate(TodoBase):
    pass


class Todo(TodoBase):
    # id: int = Field(
    #     ...,
    #     description='Unique identifier of the todo'
    # )
    pass