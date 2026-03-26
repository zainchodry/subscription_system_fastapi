# routes/profile.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.profile import Profile
from app.schemas.profile import *
from app.utils.dependencies import get_db, get_current_user

MAX_PROFILES = 5

router = APIRouter(prefix="/profiles", tags=["Profiles"])


@router.post("/")
def create_profile(data: ProfileCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    count = db.query(Profile).filter(Profile.user_id == user.id).count()

    if count >= MAX_PROFILES:
        raise HTTPException(400, "Profile limit reached")

    profile = Profile(**data.dict(), user_id=user.id)
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


@router.get("/")
def list_profiles(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(Profile).filter(Profile.user_id == user.id).all()


@router.put("/{profile_id}")
def update_profile(profile_id: int, data: ProfileUpdate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    profile = db.query(Profile).filter_by(id=profile_id, user_id=user.id).first()

    if not profile:
        raise HTTPException(404, "Profile not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(profile, key, value)

    db.commit()
    return profile


@router.delete("/{profile_id}")
def delete_profile(profile_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    profile = db.query(Profile).filter_by(id=profile_id, user_id=user.id).first()

    if not profile:
        raise HTTPException(404, "Profile not found")

    db.delete(profile)
    db.commit()
    return {"msg": "Deleted"}