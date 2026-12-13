from enum import Enum
from pydantic import BaseModel, Field
# BaseModel is a class provided by Pydantic that allows you to define data models with type validation and serialization capabilities. It is commonly used in FastAPI to define request and response models for API endpoints.
# Field is a function provided by Pydantic that allows you to define additional metadata and validation rules for model fields. It is used to specify constraints, default values, and other properties for individual fields in a Pydantic model.
from typing import Optional
# Optional is a type hint provided by the typing module in Python. It indicates that a variable or parameter can either have a specific type or be None. In the context of Pydantic models, it is used to define fields that can be optional, meaning they may or may not be present in the data being validated.

class IssueStatus(str, Enum):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"

class IssuePriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"

class IssueCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description : str = Field(min_length=5, max_length=1000)
    priority : IssuePriority = IssuePriority.medium  # set as default

class IssueUpdate(BaseModel):
    title : Optional[str] = Field(default=None, max_length=100)
    description : Optional[str] = Field(default=None, max_length=1000)
    priority : Optional[IssuePriority] = None
    status : Optional[IssueStatus] = None

class IssueOut(BaseModel):
    id: str
    title: str
    description: str
    priority: IssuePriority
    status: IssueStatus