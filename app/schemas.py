
from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="Text message to classify"
    )


class PredictionResponse(BaseModel):
    text: str
    prediction: str
    is_spam: bool
    spam_probability: float
    confidence: float


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    model_version: str
