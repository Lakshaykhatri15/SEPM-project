from datetime import date, datetime

from pydantic import BaseModel, Field


class AssignmentCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    subject: str = Field(..., min_length=1, max_length=100)
    description: str | None = None
    due_date: date


class AssignmentUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=200)
    subject: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = None
    due_date: date | None = None
    status: str | None = Field(None, pattern="^(Pending|Completed)$")


class AssignmentResponse(BaseModel):
    id: int
    title: str
    subject: str
    description: str | None
    due_date: date
    status: str
    created_at: datetime | None
    is_overdue: bool

    model_config = {"from_attributes": True}
