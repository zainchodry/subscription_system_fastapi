from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    is_kid = Column(Boolean, default=False)
    avatar = Column(String)

    user_id = Column(Integer, ForeignKey("users.id"))

    user = relationship("User", backref="profiles")