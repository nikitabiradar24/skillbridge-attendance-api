from app.db import SessionLocal
from app.models import User, Batch
from app.utils.security import hash_password

db = SessionLocal()

db.add(User(name="Trainer1", email="t@test.com", hashed_password=hash_password("1234"), role="trainer"))

for i in range(15):
    db.add(User(
        name=f"Student{i}",
        email=f"s{i}@test.com",
        hashed_password=hash_password("1234"),
        role="student"
    ))

db.commit()