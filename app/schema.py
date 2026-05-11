from pydantic import BaseModel, Field
from typing import Optional

class TestCaseRequest(BaseModel):

    message: str = Field(
        ...,
        min_length=10,
        max_length=2000,
        description="Feature or scenario for generating test cases",
        example="Create login test cases using email and password"
    )

    guideline: Optional[str] = Field(
        default=None,
        description="Additional QA guideline"
    )

    temperature: float = Field(
        default=0.3,
        ge=0.0,
        le=2.0,
        description="Controls AI creativity level"
    )

    max_tokens: int = Field(
        default=700,
        ge=100,
        le=3000,
        description="Maximum tokens returned by AI"
    )

class MetadataResponse(BaseModel):

    model: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    duration_seconds: float

class TestCaseResponse(BaseModel):

    success: bool
    answer: Optional[dict] = None
    error: Optional[str] = None
    metadata: Optional[MetadataResponse] = None