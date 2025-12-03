from fastapi import APIRouter
from .views import router as song_router

router = APIRouter(tags=['Song'])
router.include_router(song_router)
