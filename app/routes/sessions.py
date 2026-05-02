from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.models import Session as DBSession
from app.dependencies import get_current_user
from app.utils.rbac import require_role

router = APIRouter(prefix="/sessions")

def get_db():
    db = SessionLocal()
    yield db
    db.close()


@router.post("")
def create_session(data: dict, db: Session = Depends(get_db), user=Depends(get_current_user)):
    require_role(user, ["trainer"])

    session = DBSession(**data, trainer_id=user["user_id"])
    db.add(session)
    db.commit()

    return session