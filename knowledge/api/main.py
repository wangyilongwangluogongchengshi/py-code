from fastapi import APIRouter
from .inputText import router as input_text_router

router = APIRouter()

router.include_router(input_text_router)