# 📘 SkillBridge Attendance Management API

## 🚀 Live API

**Base URL:**
https://skillbridge-attendance-api-3.onrender.com

### Deployment Notes

* Hosted on **Render**
* Database: **Neon PostgreSQL**
* Environment variables configured via Render dashboard
* API is publicly accessible and tested via Swagger

---

## ⚙️ Local Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/nikitabiradar24/skillbridge-attendance-api.git
cd Task
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

```bash
venv\Scripts\activate   # Windows
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
pip install "pydantic[email]"
```

### 5. Create `.env` File

```
DATABASE_URL=your_neon_db_url
SECRET_KEY=your_secret_key
MONITORING_API_KEY=skillbridge123
```

### 6. Run Server

```bash
uvicorn app.main:app --reload
```

### 7. Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## 🔐 Test Accounts

| Role               | Email                                               | Password |
| ------------------ | --------------------------------------------------- | -------- |
| Trainer            | [trainer1@test.com](mailto:trainer1@test.com)       | 1234     |
| Trainer            | [trainer2@test.com](mailto:trainer2@test.com)       | 1234     |
| Student            | [student1@test.com](mailto:student1@test.com)       | 1234     |
| Student            | [student2@test.com](mailto:student2@test.com)       | 1234     |
| Institution        | [institution@test.com](mailto:institution@test.com) | 1234     |
| Programme Manager  | [pm@test.com](mailto:pm@test.com)                   | 1234     |
| Monitoring Officer | [monitor@test.com](mailto:monitor@test.com)         | 1234     |

---

## 🔄 API Usage (cURL Examples)

### Signup

```bash
curl -X POST http://127.0.0.1:8000/auth/signup \
-H "Content-Type: application/json" \
-d '{"name":"trainer1","email":"trainer1@test.com","password":"1234","role":"trainer"}'
```

---

### Login

```bash
curl -X POST http://127.0.0.1:8000/auth/login \
-H "Content-Type: application/json" \
-d '{"email":"trainer1@test.com","password":"1234"}'
```

---

### Create Batch (Trainer)

```bash
curl -X POST http://127.0.0.1:8000/batches \
-H "Authorization: Bearer <TOKEN>" \
-H "Content-Type: application/json" \
-d '{"name":"Batch A"}'
```

---

### Generate Invite

```bash
curl -X POST http://127.0.0.1:8000/batches/1/invite \
-H "Authorization: Bearer <TOKEN>"
```

---

### Join Batch (Student)

```bash
curl -X POST http://127.0.0.1:8000/batches/join \
-H "Authorization: Bearer <TOKEN>" \
-d '{"token":"invite_token"}'
```

---

### Create Session

```bash
curl -X POST http://127.0.0.1:8000/sessions \
-H "Authorization: Bearer <TOKEN>" \
-d '{"title":"Math","batch_id":1,"date":"2026-05-01","start_time":"10:00","end_time":"11:00"}'
```

---

### Mark Attendance

```bash
curl -X POST http://127.0.0.1:8000/attendance/mark \
-H "Authorization: Bearer <TOKEN>" \
-d '{"session_id":1,"status":"present"}'
```

---

### Get Session Attendance

```bash
curl -X GET http://127.0.0.1:8000/sessions/1/attendance \
-H "Authorization: Bearer <TOKEN>"
```

---

### Generate Monitoring Token

```bash
curl -X POST http://127.0.0.1:8000/auth/monitoring-token \
-H "Content-Type: application/json" \
-d '{"key":"skillbridge123"}'
```

---

### Monitoring Attendance

```bash
curl -X GET http://127.0.0.1:8000/monitoring/attendance \
-H "Authorization: Bearer <MONITORING_TOKEN>"
```

---

## 🧠 Schema Decisions

### batch_trainers (Many-to-Many)

* Trainers can manage multiple batches
* Batches can have multiple trainers
* Implemented using a mapping table

---

### batch_invites

* Token-based system for students to join batches
* Includes:

  * `token` (unique)
  * `expires_at`
  * `used` flag
* Prevents unauthorized access and reuse

---

### Dual Token System (Monitoring Officer)

#### 1. Standard JWT (24 hours)

* Used for login/authentication
* Contains: `user_id`, `role`

#### 2. Monitoring Token (1 hour)

* Requires API key
* Contains: `role`, `scope=read_only`
* Only valid for `/monitoring/*` endpoints

**Why?**

* Adds extra security for high-privilege access
* Prevents misuse of monitoring role

---

## ✅ Project Status

### ✔ Fully Working

* Signup & Login (JWT-based)
* Role-Based Access Control (RBAC)
* Batch creation & join via invite
* Session creation
* Attendance marking
* Monitoring endpoint (read-only + secure)
* Proper validation (422 errors)
* Duplicate handling (no 500 crashes)
* Swagger documentation

---

### ⚠ Partially Done

* Summary endpoints (basic implementation)
* Seed script (manual testing used)

---

### ❌ Not Implemented / Skipped

* Token revocation / blacklist
* Refresh tokens
* Rate limiting
* Advanced analytics dashboard

---

## 🔮 Improvements (With More Time)

* Add refresh tokens
* Implement Redis for token revocation
* Improve test coverage
* Add admin UI dashboard
* Optimize queries for large datasets

---

## 🧪 Running Tests

```bash
pytest -v
```

### Tests Cover:

* Signup/Login
* Session creation
* Attendance marking
* Monitoring endpoint restriction
* Unauthorized access handling

---

## 🔐 Security Notes

**Current Limitation:**

* Tokens cannot be revoked once issued

**Future Fix:**

* Implement token blacklist (Redis)
* Use token versioning strategy

---

## 🎯 Final Notes

This project demonstrates:

* Clean backend architecture
* Proper RBAC enforcement
* Real database integration
* Secure JWT implementation
* Deployment-ready API

---
