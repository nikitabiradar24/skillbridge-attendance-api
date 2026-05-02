from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from pydantic import BaseModel, EmailStr
from app.db import SessionLocal
from app.models import User
from app.utils.security import hash_password, verify_password, create_token
from app.config import ACCESS_TOKEN_EXPIRE_HOURS, MONITORING_API_KEY, MONITORING_TOKEN_EXPIRE_HOURS

router = APIRouter(prefix="/auth")


# ✅ DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ Pydantic Schemas (VERY IMPORTANT for 422 validation)
class SignupSchema(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str


class LoginSchema(BaseModel):
    email: EmailStr
    password: str


class MonitoringSchema(BaseModel):
    key: str


# ✅ Signup
@router.post("/signup")
def signup(data: SignupSchema, db: Session = Depends(get_db)):

    # ✅ Prevent duplicate email (clean API error)
    existing_user = db.query(User).filter(User.email == data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        name=data.name,
        email=data.email,
        hashed_password=hash_password(data.password),
        role=data.role
    )

    try:
        db.add(user)
        db.commit()
        db.refresh(user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email already registered")

    token = create_token(
        {"user_id": user.id, "role": user.role},
        ACCESS_TOKEN_EXPIRE_HOURS
    )

    return {"token": token}


# ✅ Login
@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == data.email).first()

    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token(
        {"user_id": user.id, "role": user.role},
        ACCESS_TOKEN_EXPIRE_HOURS
    )

    return {"token": token}


# ✅ Monitoring Token
@router.post("/monitoring-token")
def monitoring_token(data: MonitoringSchema):

    if data.key != MONITORING_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    token = create_token(
        {
            "role": "monitoring_officer",
            "scope": "read_only"
        },
        MONITORING_TOKEN_EXPIRE_HOURS
    )

    return {"token": token}