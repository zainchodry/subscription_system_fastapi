from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.content import Content, Genre
from app.database import get_db
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/content", tags=["Content"])


@router.get("/")
def list_content(
    search: str = None,
    genre: str = None,
    type: str = None,
    is_kid: bool = None,
    db: Session = Depends(get_db)
):
    query = db.query(Content)

    if search:
        query = query.filter(Content.title.ilike(f"%{search}%"))

    if type:
        query = query.filter(Content.content_type == type)

    if is_kid is not None:
        query = query.filter(Content.is_kid_friendly == is_kid)

    if genre:
        query = query.join(Content.genres).filter(Genre.name.ilike(f"%{genre}%"))

    return query.all()


@router.get("/{content_id}")
def detail(content_id: int, db: Session = Depends(get_db)):
    content = db.query(Content).get(content_id)

    if not content:
        raise HTTPException(404, "Not found")

    return content

@router.get("/{content_id}/play")
def play_content(content_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    content = db.query(Content).get(content_id)
    if not content:
        raise HTTPException(404, "Content not found")
        
    # Check subscription access
    from app.models.subscription import UserSubscription
    sub = db.query(UserSubscription).filter_by(user_id=user.id, is_active=True).first()
    
    if not sub:
        raise HTTPException(403, "Content access requires an active subscription")
        
    return {"play_url": f"https://cdn.example.com/stream/{content.id}/playlist.m3u8"}