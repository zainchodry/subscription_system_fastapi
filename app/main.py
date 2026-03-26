from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import auth, content, interaction, profile, subscription

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Subscription System API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(subscription.router)
app.include_router(content.router)
app.include_router(profile.router)
app.include_router(interaction.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Subscription System API"}
