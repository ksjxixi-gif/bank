from pydantic import BaseModel
from typing import List, Optional

class TextInferenceRequest(BaseModel):
    text: str
    lang: str
    session_id: Optional[str] = None

class Source(BaseModel):
    id: str
    title: str
    score: float

class TextInferenceResponse(BaseModel):
    answer: str
    sources: List[Source]
    confidence: float
    tokens_used: int
