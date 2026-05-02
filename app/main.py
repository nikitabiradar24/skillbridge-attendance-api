from fastapi import FastAPI
from app.routes import auth, batches, sessions, attendance, monitoring
from app.db import Base, engine

app = FastAPI()


# ✅ Create tables on startup
@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


# ✅ Optional root route (avoids 404)
@app.get("/")
def home():
    return {"message": "SkillBridge API is running"}


# ✅ Routers
app.include_router(auth.router)
app.include_router(batches.router)
app.include_router(sessions.router)
app.include_router(attendance.router)
app.include_router(monitoring.router)