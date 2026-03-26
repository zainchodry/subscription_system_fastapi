# app/schemas/subscription.py

from pydantic import BaseModel
from datetime import datetime


# 🔹 Plan
class PlanResponse(BaseModel):
    id: int
    name: str
    price: int

    max_profiles: int
    video_quality: str
    duration_days: int

    class Config:
        from_attributes = True


# 🔹 Subscribe Request
class SubscribeRequest(BaseModel):
    plan_id: int


# 🔹 Payment Request Mock
class PaymentRequest(BaseModel):
    card_number: str
    expiry: str
    cvv: str
    plan_id: int


# 🔹 User Subscription Response
class SubscriptionResponse(BaseModel):
    id: int
    plan: PlanResponse

    start_date: datetime
    end_date: datetime
    is_active: bool

    class Config:
        from_attributes = True