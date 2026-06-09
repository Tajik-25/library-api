# 📚 Library API

A RESTful Library Management API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **JWT Authentication**.

## 🚀 Features

- 🔐 User Registration
- 🔑 User Login with JWT Authentication
- 📖 Create Books
- 📚 Get All Books (Authenticated User Only)
- 🔍 Get Single Book by ID
- ✏️ Update Book Details
- 🗑️ Delete Books
- 👤 Each user can only access their own books

---

## 🛠️ Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- Alembic
- Passlib (bcrypt)
- Python-JOSE (JWT)
- Pydantic
- Python-dotenv

---

## 📂 Project Structure

```
library-api/
│
├── routers/
│   ├── auth_routes.py
│   ├── books.py
│   └── users.py
│
├── auth.py
├── database.py
├── models.py
├── schemas.py
├── config.py
├── main.py
├── .env
└── requirements.txt
```

---

## 🔑 Authentication

JWT Authentication is implemented using OAuth2PasswordBearer.

Protected endpoints require a valid Bearer Token.

---

## 📌 API Endpoints

### Authentication

| Method | Endpoint |
|----------|----------------|
| POST | `/auth/register` |
| POST | `/auth/login` |

### Books

| Method | Endpoint |
|----------|----------------|
| POST | `/books/` |
| GET | `/books/` |
| GET | `/books/{book_id}` |
| PUT | `/books/{book_id}` |
| DELETE | `/books/{book_id}` |

### User

| Method | Endpoint |
|----------|----------------|
| GET | `/users/` |

---

## ⚙️ Environment Variables

Create a `.env` file:

```
SECRET_KEY=your_secret_key
ALGORITHM=HS256
DATABASE_URL=postgresql://username:password@localhost/database_name
```

---

## ▶️ Installation

Clone the repository

```bash
git clone <your-repo-url>
cd library-api
```

Create virtual environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the server

```bash
uvicorn main:app --reload
```

Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## 🎯 Future Improvements

- Search Books
- Pagination
- Query Filters
- Admin Role
- Refresh Tokens
- Docker Support
- Unit Tests

---

## 👨‍💻 Author

Built with ❤️ using FastAPI and PostgreSQL for backend practice.