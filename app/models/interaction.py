from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base


class ContentInteraction(Base):
    __tablename__ = "content_interactions"

    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    content_id = Column(Integer, ForeignKey("contents.id"))

    action = Column(String)  # like / dislike

    user = relationship("User")
    content = relationship("Content")

    __table_args__ = (
        UniqueConstraint('user_id', 'content_id', name='unique_user_content'),
    )