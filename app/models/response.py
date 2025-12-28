from pydantic import BaseModel


class ContextOutput(BaseModel):
    suggested_detail: str
    confidence: float
    reason: str
