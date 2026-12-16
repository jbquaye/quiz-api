<div align="center">

# 📝 Quiz API

**A Django REST backend for creating and taking time-limited quizzes**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/DRF-A30000?style=for-the-badge&logo=django&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)

*Capstone project, ALX Back-End Web Development*

</div>

Educators create quizzes with optional time limits. Students take them, submit answers, and get scored automatically.

📖 **Interactive API docs (Swagger):** `/api/docs/` once the server is running

---

## 🚀 Features

- **Role-based access:** users register as `student` or `educator`
- **Quiz creation:** educators build quizzes with multiple-choice questions and answers in a single request
- **Optional time limit:** set `duration_minutes` (0 means unlimited)
- **Automatic scoring:** scores are calculated and stored per attempt
- **Attempt history:** students can view their past attempts
- **Safe quiz delivery:** correct answers are never exposed when quizzes are listed or retrieved
- **JWT authentication** with access and refresh tokens
- **OpenAPI docs** generated with drf-spectacular

---

## ⚙️ Tech Stack

- Python, Django, Django REST Framework
- SimpleJWT (authentication)
- drf-spectacular (Swagger / ReDoc docs)
- SQLite by default, configurable through `DATABASE_URL`
- Deployed on Render with Gunicorn

---

## 🔐 Authentication

Uses JWT (Bearer token). Send this header on protected routes:

```
Authorization: Bearer <access_token>
```

---

## 📌 API Endpoints

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | `/api/auth/register/` | Register a user | Public |
| POST | `/api/auth/token/` | Log in and get tokens | Public |
| POST | `/api/auth/token/refresh/` | Refresh access token | Public |
| POST | `/api/quizzes/create/` | Create a quiz | Educators |
| GET | `/api/quizzes/` | List quizzes | Authenticated |
| GET | `/api/quizzes/<quiz_id>/` | Retrieve a quiz | Authenticated |
| POST | `/api/quizzes/<quiz_id>/start/` | Start a quiz (timer begins) | Students |
| POST | `/api/quizzes/<quiz_id>/submit/` | Submit answers (once, within the time limit) | Students |
| GET | `/api/attempts/` | Your attempt history | Students |

### Examples

**Register**
```json
{
  "username": "kofi",
  "email": "kofi@test.com",
  "password": "thefreshboy123",
  "role": "student"
}
{
  "username": "educator1",
  "email": "educator1@test.com",
  "password": "theuglyboy123",
  "role": "educator"
}
```

**Create quiz (educators only)**
```json
{
  "title": "Math Quiz",
  "description": "Simple math questions",
  "duration_minutes": 10,
  "questions": [
    {
      "text": "2+2?",
      "answers": [
        {"text": "3", "is_correct": false},
        {"text": "4", "is_correct": true}
      ]
    }
  ]
}
```

**Submit answers**
```json
{
  "answers": [
    {"question": 1, "selected_answer": 2}
  ]
}
```

---

## 🧪 Running Locally

1. Clone the repository and open the folder
2. Create and activate a virtual environment
3. Install dependencies:

```
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:

```
SECRET_KEY=your-secret-key
DEBUG=True
```

5. Run migrations and start the server:

```
python manage.py migrate
python manage.py runserver
```

Then open `http://127.0.0.1:8000/api/docs/`.

---

## 🛣️ Roadmap

- [x] Dedicated "start quiz" endpoint so the timer begins before submission
- [x] Restrict each student to one submission per quiz
- [x] Enforce student-only submission
- [x] Add automated tests

---

## ✅ Running Tests
```
python manage.py test
```
---

## 📄 License

This project is for learning and educational purposes.
