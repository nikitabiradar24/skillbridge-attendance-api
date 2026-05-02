from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import uuid

from app.db import SessionLocal
from app.models import Batch, BatchInvite, BatchStudent
from app.dependencies import get_current_user
from app.utils.rbac import require_role

router = APIRouter(prefix="/batches")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("")
def create_batch(data: dict, db: Session = Depends(get_db), user=Depends(get_current_user)):
    require_role(user, ["trainer", "institution"])

    batch = Batch(
        name=data["name"],
        institution_id=data["institution_id"]
    )
    db.add(batch)
    db.commit()
    db.refresh(batch)

    return batch


@router.post("/{id}/invite")
def generate_invite(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    require_role(user, ["trainer"])

    token = str(uuid.uuid4())

    invite = BatchInvite(
        batch_id=id,
        token=token,
        created_by=user["user_id"],
        expires_at=datetime.utcnow() + timedelta(hours=24)
    )

    db.add(invite)
    db.commit()

    return {"invite_token": token}

@router.get("/{id}/summary")
def batch_summary(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    require_role(user, ["institution"])

    total = db.execute("SELECT COUNT(*) FROM attendance WHERE session_id IN (SELECT id FROM sessions WHERE batch_id=:id)", {"id": id}).scalar()

    return {"batch_id": id, "attendance_count": total}
@router.post("/join")
def join_batch(data: dict, db: Session = Depends(get_db), user=Depends(get_current_user)):
    require_role(user, ["student"])

    invite = db.query(BatchInvite).filter(
        BatchInvite.token == data["token"],
        BatchInvite.used == False
    ).first()

    if not invite:
        raise HTTPException(404, "Invalid invite")

    if invite.expires_at < datetime.utcnow():
        raise HTTPException(400, "Invite expired")

    db.add(BatchStudent(batch_id=invite.batch_id, student_id=user["user_id"]))
    invite.used = True

    db.commit()

    return {"message": "Joined batch"}