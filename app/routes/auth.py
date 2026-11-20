from fastapi import Request, APIRouter
from fastapi.params import Form, Depends
from fastapi.responses import HTMLResponse
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.auth import check_credentials, login_user, logout_user
from app.database import get_db
from app.templates import templates

router = APIRouter()

@router.get("/login", response_class=HTMLResponse)
def student_login(request: Request, error: str | None = None):
    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={"error": error}
    )

@router.post("/api/login", response_class=RedirectResponse)
def login(
        request: Request,
        db: Session = Depends(get_db),
        username: str = Form(),
        password: str = Form()
):
    if not check_credentials(db, username, password):
        return RedirectResponse("/login?error=wrong", status_code=302)
    response = RedirectResponse("/students", status_code=302)
    login_user(response, username)
    return response

@router.post("/api/logout", response_class=RedirectResponse)
def logout(request: Request):
    response = RedirectResponse("/login", status_code=302)
    logout_user(response, request)
    return response