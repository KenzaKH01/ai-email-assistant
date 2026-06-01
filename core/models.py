from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class EmailCategory(str,Enum):
    COMPLAINT = "complaint"
    SUPPORT = "support"
    INFORMATION_REQUEST = "information_request"
    SALES = "sales"
    URGENT = "urgent"
    SPAM = "spam"
    OTHER = "other"
class Email(BaseModel):
    subject: str
    sender: str
    body: str
    received_at: datetime = Field(default_factory=datetime.now)


class ClassificationResult(BaseModel):
    category: EmailCategory
    confidence: float
    reasoning: str


class SummaryResult(BaseModel):
    summary: str
    key_points: list[str]


class Task(BaseModel):
    description: str
    deadline: Optional[str] = None
    priority: str = "normal"


class PlannerResult(BaseModel):
    tasks: list[Task]
    has_deadline: bool


class ResponderResult(BaseModel):
    draft_reply: str
    tone: str


class ProcessedEmail(BaseModel):
    email: Email
    classification: Optional[ClassificationResult] = None
    summary: Optional[SummaryResult] = None
    responder: Optional[ResponderResult] = None
    planner: Optional[PlannerResult] = None
    processed_at: datetime = Field(default_factory=datetime.now)    
