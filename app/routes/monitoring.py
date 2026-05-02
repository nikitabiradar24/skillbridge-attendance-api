from fastapi import APIRouter, HTTPException, Request
from jose import jwt
from app.config import SECRET_KEY, ALGORITHM

router = APIRouter(prefix="/monitoring")


def verify_monitoring_token(request: Request):
    token = request.headers.get("Authorization")
    if not token:
        raise HTTPException(401, "Missing token")

    token = token.split(" ")[1]

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        if payload.get("role") != "monitoring_officer":
            raise HTTPException(401, "Invalid role")

        if payload.get("scope") != "read_only":
            raise HTTPException(401, "Invalid scope")

        return payload
    except:
        raise HTTPException(401, "Invalid token")


@router.get("/attendance")
def monitoring_attendance(request: Request):
    verify_monitoring_token(request)
    return {"data": "Full attendance read-only"}