# app/schemas/interaction.py

from pydantic import BaseModel


# 🔹 Like / Dislike
class InteractionCreate(BaseModel):
    content_id: int
    action: str  # like / dislike


# 🔹 Stats Response
class InteractionStats(BaseModel):
    likes: int
    dislikes: int