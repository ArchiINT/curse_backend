from fastapi import APIRouter
from api.v1.song import routers as song_routers


router = APIRouter(prefix='/api/v1')

router.include_router(song_routers.router)
