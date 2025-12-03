from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class Song:
    id: int
    title: str
    description: str


@dataclass(slots=True)
class SongCreateDTO:
    title: str
    description: str


@dataclass(slots=True)
class SongUpdateDTO:
    title: Optional[str] = None
    description: Optional[str] = None