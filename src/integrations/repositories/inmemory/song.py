from typing import Dict, Optional

from domain.song.repository import AbstractSongRepository
from domain.song.models import Song, SongCreateDTO, SongUpdateDTO
from domain.song.exsceptions import SongNotFoundError

# inherit (obj, id, update, create)
class InMemorySongRepository(AbstractSongRepository):
    def __init__(self, storage: Optional[Dict[int, Song]] = None) -> None:
        self.storage: Dict[int, Song] = storage.copy() if storage else {}
    
    def get(self, entity_id: int) -> Song:
        try:
            return self.storage[entity_id]
        except KeyError:
            raise SongNotFoundError(entity_id)
        
    
    def list(self, *, limit: int = 100, offset: int = 0) -> list[Song]: # * get paramethes with name list(10,20)False, only (limit=10, etc)
        songs = list(self.storage.values())
        return songs[offset:offset + limit]

        
    def create(self, dto: SongCreateDTO) -> Song:
        if self.storage:
            last_id = list(self.storage)[-1]
            next_id = last_id + 1
        else:
            next_id = 1
        song = Song(id=next_id, title=dto.title, description=dto.description)
        self.storage[next_id] = song
        return song
        
    def update(self, entity_id: int, dto: SongUpdateDTO) -> Song:
        if entity_id not in self.storage:
            raise SongNotFoundError(entity_id)
        existing = self.storage[entity_id]
        updated = Song(
            id=existing.id,
            title = dto.title if dto.title is not None else existing.title,
            description=dto.description if dto.description is not None else existing.description
        )
        self.storage[entity_id] = updated
        return updated
        
    def delete(self, entity_id: int) -> None:
        if entity_id not in self.storage:
            raise SongNotFoundError(entity_id)
        del self.storage[entity_id]
