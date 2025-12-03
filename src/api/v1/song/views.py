from fastapi import status, APIRouter, Request, Query, Path
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, Field
from typing import Annotated


router = APIRouter(prefix="/songs")










# class Song(BaseModel):
#     id: None | int = None
#     name: str 
#     author: str
#     genre: str
    
# class Filter(BaseModel):
#     songs: list[Song]
#     limit: int = Field(default=10, ge=1, le=100)
#     offset: int = Field(default=0, ge=0, le=100)

# _db: dict[int, Song] = {}


# @router.get("/{song_id}", response_model=Song)
# async def root(song_id: Annotated[int, Path(ge=0, le=100)]):
#     if song_id not in _db:
#         return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={})
#     return JSONResponse(_db[song_id].model_dump(mode='json'), status_code=status.HTTP_200_OK)
    

# @router.get("", response_model=Song)
# async def show_all(limit: int | int = 10, offset: int | int = 0):
#     songs: list[Song] = list(_db.values())
#     songs = songs[offset:offset+limit]
#     return JSONResponse([song.model_dump(mode='json') for song in songs], status_code=status.HTTP_200_OK)
    
# @router.post("/", response_model=Song)
# async def add_book(payload: Song): 
#     if payload.id is not None:
#         key = payload.id
#     else:
#         key = 1 if not _db.keys() else list(_db.keys())[-1] + 1 
#         payload.id = key
#     _db[key] = payload
#     return JSONResponse(payload.model_dump(mode='json'), status_code=status.HTTP_201_CREATED)

# @router.put("/{song_id}", response_model=Song)
# async def update_book(song_id: int, song: Song):
#     if song_id in _db:
#         _db[song_id] = song
#         if song.id is None:
#             song.id = song_id
#         return JSONResponse(song.model_dump(mode='json'), status_code=status.HTTP_200_OK)
#     return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={})
    
    
# @router.delete("/{song_id}", response_model=Song)
# async def delete_book(song_id: int):
#     if song_id not in _db:
#         return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={})
#     del _db[song_id]
#     return JSONResponse(content={}, status_code=status.HTTP_200_OK)

