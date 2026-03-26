from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.models.interaction import ContentInteraction
from app.schemas.interaction import *
from app.database import get_db
from app.utils.dependencies import *

router = APIRouter(prefix="/interactions", tags=["Interactions"])


@router.post("/")
def react(data: InteractionCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    obj = db.query(ContentInteraction).filter_by(
        user_id=user.id,
        content_id=data.content_id
    ).first()

    if not obj:
        obj = ContentInteraction(user_id=user.id, content_id=data.content_id)

    obj.action = data.action
    db.add(obj)
    db.commit()

    return {"msg": "Saved"}


@router.get("/stats/{content_id}")
def stats(content_id: int, db: Session = Depends(get_db)):
    likes = db.query(ContentInteraction).filter_by(content_id=content_id, action="like").count()
    dislikes = db.query(ContentInteraction).filter_by(content_id=content_id, action="dislike").count()

    return {"likes": likes, "dislikes": dislikes}