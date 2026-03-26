# app/schemas/content.py

from pydantic import BaseModel
from datetime import date
from typing import List, Optional


# 🔹 Genre
class GenreBase(BaseModel):
    name: str


class GenreResponse(GenreBase):
    id: int

    class Config:
        from_attributes = True


# 🔹 Episode
class EpisodeBase(BaseModel):
    title: str
    episode_number: int
    season_number: int
    video_url: str
    duration: int


class EpisodeResponse(EpisodeBase):
    id: int

    class Config:
        from_attributes = True


# 🔹 Content Create
class ContentCreate(BaseModel):
    title: str
    description: str
    content_type: str  # movie / series
    release_date: date

    is_kid_friendly: bool = False

    thumbnail: str
    video_url: Optional[str] = None

    genre_ids: List[int]


# 🔹 Content List
class ContentListResponse(BaseModel):
    id: int
    title: str
    content_type: str
    thumbnail: str

    class Config:
        from_attributes = True


# 🔹 Content Detail
class ContentDetailResponse(BaseModel):
    id: int
    title: str
    description: str
    content_type: str
    release_date: date

    is_kid_friendly: bool
    thumbnail: str
    video_url: Optional[str]

    genres: List[GenreResponse]
    episodes: List[EpisodeResponse]

    class Config:
        from_attributes = True