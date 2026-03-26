
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.models.subscription import *
from app.schemas.subscription import *
from app.database import get_db
from app.utils.dependencies import *

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])


@router.get("/plans")
def get_plans(db: Session = Depends(get_db)):
    return db.query(SubscriptionPlan).all()


@router.post("/subscribe")
def subscribe(data: SubscribeRequest, db: Session = Depends(get_db), user=Depends(get_current_user)):
    plan = db.query(SubscriptionPlan).get(data.plan_id)

    if not plan:
        raise HTTPException(404, "Plan not found")

    # deactivate old
    db.query(UserSubscription).filter_by(user_id=user.id, is_active=True).update({"is_active": False})

    sub = UserSubscription(
        user_id=user.id,
        plan_id=plan.id,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=plan.duration_days),
        is_active=True
    )

    db.add(sub)
    db.commit()
    return {"msg": "Subscribed"}

@router.post("/checkout")
def mock_checkout(data: PaymentRequest, db: Session = Depends(get_db), user=Depends(get_current_user)):
    plan = db.query(SubscriptionPlan).get(data.plan_id)
    if not plan:
        raise HTTPException(404, "Plan not found")
        
    if not data.card_number or len(data.card_number) < 12:
        raise HTTPException(400, "Invalid payment details")
        
    # deactivate old subscriptions
    db.query(UserSubscription).filter_by(user_id=user.id, is_active=True).update({"is_active": False})

    sub = UserSubscription(
        user_id=user.id,
        plan_id=plan.id,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=plan.duration_days),
        is_active=True
    )

    db.add(sub)
    db.commit()
    return {"msg": f"Payment successful. Subscribed to {plan.name} plan"}


@router.get("/me")
def my_subscription(db: Session = Depends(get_db), user=Depends(get_current_user)):
    sub = db.query(UserSubscription).filter_by(user_id=user.id, is_active=True).first()

    if not sub:
        raise HTTPException(404, "No active subscription")

    return sub


@router.post("/cancel")
def cancel(db: Session = Depends(get_db), user=Depends(get_current_user)):
    sub = db.query(UserSubscription).filter_by(user_id=user.id, is_active=True).first()

    if not sub:
        raise HTTPException(400, "No subscription")

    sub.is_active = False
    db.commit()
    return {"msg": "Cancelled"}