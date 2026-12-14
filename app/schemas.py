from datetime import date, datetime, timedelta

from pydantic import BaseModel, Field, field_validator

DISTANT_PAST_YEARS = 2


class AssignmentCreate(BaseModel):
    title: str = Field(
        ..., min_length=1, max_length=200,
        json_schema_extra={"description": "Assignment title (required, 1–200 characters)"},
    )
    subject: str = Field(
        ..., min_length=1, max_length=100,
        json_schema_extra={"description": "Subject or course name (required, 1–100 characters)"},
    )
    description: str | None = None
    due_date: date = Field(
        ...,
        json_schema_extra={"description": "Due date in YYYY-MM-DD format (required)"},
    )

    @field_validator("title", "subject", mode="before")
    @classmethod
    def strip_whitespace(cls, v: str) -> str:
        if isinstance(v, str):
            return v.strip()
        return v

    @field_validator("description", mode="before")
    @classmethod
    def empty_description_to_none(cls, v: str | None) -> str | None:
        if isinstance(v, str):
            v = v.strip()
            return v if v else None
        return v

    @field_validator("due_date")
    @classmethod
    def reject_distant_past(cls, v: date) -> date:
        cutoff = date.today() - timedelta(days=DISTANT_PAST_YEARS * 365)
        if v < cutoff:
            raise ValueError(f"Due date must not be more than {DISTANT_PAST_YEARS} years in the past.")
        return v


class AssignmentUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=200)
    subject: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = None
    due_date: date | None = None
    status: str | None = Field(None, pattern="^(Pending|Completed)$")

    @field_validator("title", "subject", mode="before")
    @classmethod
    def strip_whitespace(cls, v: str | None) -> str | None:
        if isinstance(v, str):
            return v.strip()
        return v

    @field_validator("description", mode="before")
    @classmethod
    def empty_description_to_none(cls, v: str | None) -> str | None:
        if isinstance(v, str):
            v = v.strip()
            return v if v else None
        return v

    @field_validator("due_date")
    @classmethod
    def reject_distant_past(cls, v: date | None) -> date | None:
        if v is None:
            return v
        cutoff = date.today() - timedelta(days=DISTANT_PAST_YEARS * 365)
        if v < cutoff:
            raise ValueError(f"Due date must not be more than {DISTANT_PAST_YEARS} years in the past.")
        return v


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
