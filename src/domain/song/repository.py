from domain.repositories.abstrakt import AbstractRepository
from .models import Song, SongCreateDTO, SongUpdateDTO
from abc import ABC

class AbstractSongRepository(AbstractRepository[Song, int, SongUpdateDTO, SongCreateDTO], ABC):
    """Abstract base class for song repositories."""
