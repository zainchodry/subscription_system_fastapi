from app.database import SessionLocal, engine, Base
from app.models.subscription import SubscriptionPlan
from app.models.content import Content, Genre
from app.models.user import User
from app.utils.dependencies import hash_password
from datetime import date

Base.metadata.create_all(bind=engine)

db = SessionLocal()

print("Seeding plans...")
plans = [
    SubscriptionPlan(name="Basic", price=999, max_profiles=1, video_quality="720p", duration_days=30),
    SubscriptionPlan(name="Standard", price=1499, max_profiles=3, video_quality="1080p", duration_days=30),
    SubscriptionPlan(name="Premium", price=1999, max_profiles=5, video_quality="4K", duration_days=30),
]

for plan in plans:
    existing = db.query(SubscriptionPlan).filter_by(name=plan.name).first()
    if not existing:
        db.add(plan)

db.commit()

print("Seeding genres...")
action = db.query(Genre).filter_by(name="Action").first()
comedy = db.query(Genre).filter_by(name="Comedy").first()
if not action:
    action = Genre(name="Action")
    db.add(action)
if not comedy:
    comedy = Genre(name="Comedy")
    db.add(comedy)
db.commit()

print("Seeding content...")
c1_existing = db.query(Content).filter_by(title="Explosion Movie").first()
if not c1_existing:
    c1 = Content(title="Explosion Movie", description="Action packed movie", content_type="movie", release_date=date(2024, 1, 1), is_kid_friendly=False)
    c1.genres.append(action)
    db.add(c1)

c2_existing = db.query(Content).filter_by(title="Funny Kids Show").first()
if not c2_existing:
    c2 = Content(title="Funny Kids Show", description="Kids laugh a lot", content_type="series", release_date=date(2023, 1, 1), is_kid_friendly=True)
    c2.genres.append(comedy)
    db.add(c2)

db.commit()

print("Seeding admin user...")
admin = db.query(User).filter_by(email="admin@example.com").first()
if not admin:
    admin = User(username="admin", email="admin@example.com", password=hash_password("admin123"), is_active=True, is_admin=True)
    db.add(admin)
    db.commit()

db.close()
print("Done seeding.")
