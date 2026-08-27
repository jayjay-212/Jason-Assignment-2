from datetime import date

from pydantic import BaseModel, Field


class AssignmentCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    due_date: date
    done: bool = False


class Assignment(BaseModel):
    id: int
    title: str = Field(min_length=3, max_length=100)
    due_date: date
    done: bool = False