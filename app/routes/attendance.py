from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.models import Attendance, BatchStudent, Session as DBSession
from app.dependencies import get_current_user
from app.utils.rbac import require_role

router = APIRouter(prefix="/attendance")

def get_db():
    db = SessionLocal()
    yield db
    db.close()


@router.post("/mark")
def mark_attendance(data: dict, db: Session = Depends(get_db), user=Depends(get_current_user)):
    require_role(user, ["student"])

    session = db.query(DBSession).filter(DBSession.id == data["session_id"]).first()
    if not session:
        raise HTTPException(404, "Session not found")

    enrolled = db.query(BatchStudent).filter(
        BatchStudent.batch_id == session.batch_id,
        BatchStudent.student_id == user["user_id"]
    ).first()

    if not enrolled:
        raise HTTPException(403, "Not enrolled")

    attendance = Attendance(
        session_id=data["session_id"],
        student_id=user["user_id"],
        status=data["status"]
    )

    db.add(attendance)
    db.commit()

    return {"message": "Attendance marked"}


@router.get("/sessions/{id}/attendance")
def get_attendance(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    require_role(user, ["trainer"])

    records = db.query(Attendance).filter(Attendance.session_id == id).all()
    return records