from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_signup():
    res = client.post("/auth/signup", json={
        "name": "test",
        "email": "test@test.com",
        "password": "1234",
        "role": "student"
    })
    assert res.status_code == 200
    assert "token" in res.json()