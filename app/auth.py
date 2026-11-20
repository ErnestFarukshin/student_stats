import hashlib
import secrets

from fastapi.responses import Response
from sqlalchemy import select
from sqlalchemy.orm import Session
from starlette.requests import Request

from app.models.users import Users

USERS = {
    "admin": hashlib.sha256("12345".encode()).hexdigest(),
}

SESSIONS = {}

def hash_password(password: str):
    return hashlib.sha256(password.encode()).hexdigest()

def check_credentials(db: Session, username: str, password: str) -> bool:
    user = db.scalar(select(Users).where(Users.username == username).select_from(Users))
    print(select(Users).where(Users.username == username).select_from(Users))
    print(db.scalar(select(Users).where(Users.username == username).select_from(Users)))
    if user is None:
        return False
    if user.password != hash_password(password):
        return False
    return True

def login_user(response: Response, username: str):
    session_id = secrets.token_hex(16)
    SESSIONS[session_id] = username
    response.set_cookie("session_id", session_id)
    return session_id

def get_current_user(request: Request):
    session_id = request.cookies.get("session_id")
    if not session_id:
        return None
    return SESSIONS.get(session_id)

def logout_user(response: Response, request: Request):
    session_id = request.cookies.get("session_id")
    if session_id is not None:
        SESSIONS.pop(session_id, None)
    response.delete_cookie("session_id")

