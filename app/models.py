from typing import Optional
from pydantic import BaseModel, Field, field_validator


class QuizRequest(BaseModel):
    text: str = Field(..., min_length=10, description="text passage to generate quiz from")
    difficulty: Optional[str] = Field(default="medium", description="difficulty level")
    num_questions: Optional[int] = Field(default=3, ge=1, le=10, description="number of quiz questions")
    
    @field_validator("difficulty")
    @classmethod
    def validate_difficulty(cls, v):
        if v not in ["easy", "medium", "hard"]:
            raise ValueError("difficulty must be one of: easy, medium, hard")
        return v


class QuizResponse(BaseModel):
    summary: str
    questions: list[str]
    answers: list[str]
    challenge: str

