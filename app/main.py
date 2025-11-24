from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from app.models import QuizRequest, QuizResponse
from app.quiz_service import generate_quiz
from app.llm_client import model_runner


@asynccontextmanager
async def lifespan(app: FastAPI):
    """load model on startup"""
    model_runner.load_model()
    yield


app = FastAPI(
    title="mistral micro tutor",
    description="generate study aids from text using a small mistral model",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/health")
async def health_check():
    """simple health check endpoint"""
    return {"status": "ok"}


@app.post("/generate_quiz", response_model=QuizResponse)
async def create_quiz(request: QuizRequest):
    """generate a structured quiz from input text"""
    try:
        response = generate_quiz(request)
        return response
    except ValueError as e:
        # handle json parsing or validation errors
        raise HTTPException(status_code=500, detail=f"failed to generate valid quiz: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"error generating quiz: {str(e)}")

