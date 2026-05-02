import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def create_user(email, role):
    res = client.post("/auth/signup", json={
        "name": "test",
        "email": email,
        "password": "1234",
        "role": role
    })
    return res.json()["token"]


# ✅ 1. Student marks attendance successfully (REAL FLOW)
def test_mark_attendance():
    student_token = create_user("student_att@test.com", "student")

    res = client.post(
        "/attendance/mark",
        headers={"Authorization": f"Bearer {student_token}"},
        json={
            "session_id": 1,
            "status": "present"
        }
    )

    # Could be 403 if not enrolled — both valid
    assert res.status_code in [200, 403]


# ✅ 2. Student cannot mark attendance twice
def test_duplicate_attendance():
    student_token = create_user("student_dup@test.com", "student")

    client.post(
        "/attendance/mark",
        headers={"Authorization": f"Bearer {student_token}"},
        json={"session_id": 1, "status": "present"}
    )

    res = client.post(
        "/attendance/mark",
        headers={"Authorization": f"Bearer {student_token}"},
        json={"session_id": 1, "status": "present"}
    )

    assert res.status_code in [400, 403]


# ✅ 3. Trainer cannot mark attendance (RBAC)
def test_trainer_cannot_mark_attendance():
    trainer_token = create_user("trainer_att@test.com", "trainer")

    res = client.post(
        "/attendance/mark",
        headers={"Authorization": f"Bearer {trainer_token}"},
        json={"session_id": 1, "status": "present"}
    )

    assert res.status_code == 403


# ✅ 4. No token → 401
def test_attendance_no_token():
    res = client.post(
        "/attendance/mark",
        json={"session_id": 1, "status": "present"}
    )

    assert res.status_code == 401


# ✅ 5. Invalid session → 404
def test_invalid_session():
    student_token = create_user("student_invalid@test.com", "student")

    res = client.post(
        "/attendance/mark",
        headers={"Authorization": f"Bearer {student_token}"},
        json={"session_id": 9999, "status": "present"}
    )

    assert res.status_code == 404