# fastapi-jwt-auth

A learning project exploring FastAPI fundamentals with JWT-based authentication, role-based access control, and file uploads.

## Features

- User registration and login with JWT tokens
- Protected routes using Bearer token authentication
- Admin role with access to user management endpoints
- Avatar upload per user (one image, auto-replaces the previous one)
- Basic rate limiting (10 requests/minute per IP)

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
pip install fastapi uvicorn python-jose[cryptography] python-decouple python-multipart pydantic[email]
```

Create a `.env` file in the project root:

```
secret=your_secret_key_here
algorithm=HS256
```

Create the avatars directory:

```bash
mkdir avatars
```

## Run

```bash
uvicorn main:app --reload
```

API docs available at `http://127.0.0.1:8000/docs`

## Endpoints

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| GET | `/` | — | Health check |
| GET | `/posts` | — | List all posts |
| GET | `/posts/{id}` | — | Get a single post |
| POST | `/posts` | JWT | Create a post |
| POST | `/user/signup` | — | Register a new user |
| POST | `/user/login` | — | Login and receive a token |
| POST | `/user/avatar` | JWT | Upload your avatar (replaces existing) |
| GET | `/users` | Admin JWT | List all users |

## Notes

- Data is stored in memory — it resets on server restart
- To create an admin user, include `"is_admin": true` in the signup body
