from fastapi import Request, APIRouter
from fastapi.responses import HTMLResponse
from fastapi.responses import RedirectResponse

from app.auth import get_current_user
from app.database import SessionLocal
from app.db_api import get_student_by_id
from app.models.students import Students
from app.templates import templates

router = APIRouter()

def require_user(request: Request):
    user = get_current_user(request)
    if user is None:
        return RedirectResponse("/login", status_code=302)
    return user


@router.get("/students/{id}", response_class=HTMLResponse)
def student_info(id: int, request: Request):
    user = require_user(request)
    if isinstance(user, RedirectResponse):
        return user

    student = get_student_by_id(id)
    return templates.TemplateResponse(
        request=request,
        name="student.html",
        context={"student": student}
    )


@router.get("/students", response_class=HTMLResponse)
def students_info(request: Request):
    user = require_user(request)
    if isinstance(user, RedirectResponse):
        return user

    db = SessionLocal()
    try:
        students = db.query(Students).order_by(Students.id).all()
        return templates.TemplateResponse(
            request=request,
            name="students.html",
            context={"students": students}
        )
    finally:
        db.close()
