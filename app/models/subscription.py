from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime, timedelta
from app.database import Base


class SubscriptionPlan(Base):
    __tablename__ = "subscription_plans"

    id = Column(Integer, primary_key=True)
    name = Column(String)  # basic / standard / premium
    price = Column(Integer)

    max_profiles = Column(Integer)
    video_quality = Column(String)

    duration_days = Column(Integer)


class UserSubscription(Base):
    __tablename__ = "user_subscriptions"

    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    plan_id = Column(Integer, ForeignKey("subscription_plans.id"))

    start_date = Column(DateTime, default=datetime.utcnow)
    end_date = Column(DateTime)

    is_active = Column(Boolean, default=True)

    user = relationship("User", backref="subscriptions")
    plan = relationship("SubscriptionPlan")

    def set_expiry(self):
        if not self.end_date:
            self.end_date = self.start_date + timedelta(days=self.plan.duration_days)