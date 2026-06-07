from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from database import fake_users_db
from models import LoginRequest
from utils import verify_password
from auth import create_access_token, verify_token
from datetime import datetime, timedelta
from jose import jwt

app = FastAPI()

SECRET_KEY = "mysecretkey123"
ALGORITHM = "HS256"

fake_users_db = {
    "admin": {
        "username": "admin",
        "hashed_password": "1234",
        "role": "admin"
    }
}

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=30)
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


@app.post("/login")
def login(user: LoginRequest):
    db_user = fake_users_db.get(user.username)

    if not db_user:
        raise HTTPException(status_code=400, detail="User not found")

    if user.password != db_user["hashed_password"]:
        raise HTTPException(status_code=400, detail="Wrong password")

    token = create_access_token({
    "sub": user.username,
    "role": db_user["role"]
})

    return {
    "access_token": token,
    "token_type": "bearer"
}



def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = verify_token(token)

    if payload is None:
        raise HTTPException(status_code=401, detail="Invalid token")

    return payload


@app.get("/profile")
def profile(user=Depends(get_current_user)):
    return {
        "user": user["sub"],
        "role": user["role"]
    }


@app.get("/admin")
def admin_panel(user=Depends(get_current_user)):

    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not allowed")

    return {"message": "Welcome admin"}


