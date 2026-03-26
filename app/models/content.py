from sqlalchemy import Column, Integer, String, Text, Boolean, Date, ForeignKey, Table
from sqlalchemy.orm import relationship
from app.database import Base


content_genre = Table(
    "content_genre",
    Base.metadata,
    Column("content_id", Integer, ForeignKey("contents.id")),
    Column("genre_id", Integer, ForeignKey("genres.id"))
)


class Genre(Base):
    __tablename__ = "genres"

    id = Column(Integer, primary_key=True)
    name = Column(String)


class Content(Base):
    __tablename__ = "contents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(Text)

    content_type = Column(String)  # movie / series
    release_date = Column(Date)

    is_kid_friendly = Column(Boolean, default=False)

    thumbnail = Column(String)
    video_url = Column(String, nullable=True)

    genres = relationship("Genre", secondary=content_genre, backref="contents")


class Episode(Base):
    __tablename__ = "episodes"

    id = Column(Integer, primary_key=True)
    title = Column(String)

    episode_number = Column(Integer)
    season_number = Column(Integer)

    video_url = Column(String)
    duration = Column(Integer)

    content_id = Column(Integer, ForeignKey("contents.id"))

    content = relationship("Content", backref="episodes")