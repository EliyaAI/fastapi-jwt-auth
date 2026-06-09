# JWT Auth API (FastAPI)

This is a simple authentication system using FastAPI and JWT.

## Features
- User login
- JWT token generation
- Protected routes (/profile, /admin)
- Role-based access control

## Tech Stack
- FastAPI
- Python
- JWT (python-jose)

## How to run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
