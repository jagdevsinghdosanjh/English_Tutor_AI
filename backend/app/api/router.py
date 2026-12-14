from fastapi import APIRouter
from app.api.v1 import auth, tutor, lessons, quizzes, progress, vocabulary

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(tutor.router, prefix="/tutor", tags=["AI tutor"])
api_router.include_router(lessons.router, prefix="/lessons", tags=["Lessons"])
api_router.include_router(quizzes.router, prefix="/quizzes", tags=["Quizzes"])
api_router.include_router(progress.router, prefix="/progress", tags=["Progress"])
api_router.include_router(vocabulary.router, prefix="/vocabulary", tags=["Vocabulary"])
