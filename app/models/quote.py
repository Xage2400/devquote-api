from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
import uuid


class QuoteCreate(BaseModel):
    text: str = Field(..., min_length=5, max_length=500, description="The quote text")
    author: str = Field(..., min_length=1, max_length=100, description="Quote author")
    category: Optional[str] = Field(default="general", description="Category e.g. motivation, python, life")


class QuoteResponse(BaseModel):
    id: str
    text: str
    author: str
    category: str
    likes: int
    submitted_by: str
    created_at: str


class QuoteDB(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    text: str
    author: str
    category: str = "general"
    likes: int = 0
    submitted_by: str = "anonymous"
    created_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
