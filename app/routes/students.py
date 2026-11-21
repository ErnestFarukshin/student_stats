from fastapi import Request, APIRouter, Form
from fastapi.params import Depends
from fastapi.responses import HTMLResponse
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.db_api import get_student_by_id, get_student_stats, update_student_by_id
from app.models.students import Students
from app.templates import templates

router = APIRouter()

CAN_EDIT_STUDENTS = ("admin", "moderator")

def require_user(db: Session, request: Request):
    user = get_current_user(db, request)
    if user is None:
        return RedirectResponse("/login", status_code=302)
    return user


@router.get("/students/{id}", response_class=HTMLResponse)
def student_info(
        id: int,
        request: Request,
        db: Session = Depends(get_db),
):
    user = require_user(db, request)
    if isinstance(user, RedirectResponse):
        return user

    student = get_student_by_id(db, id)
    return templates.TemplateResponse(
        request=request,
        name="student.html",
        context={"student": student}
    )


@router.get("/students/{student_id}/edit", response_class=HTMLResponse)
def student_edit_page(
        student_id: int,
        request: Request,
        db: Session = Depends(get_db)
):
    user = require_user(db, request)
    if isinstance(user, RedirectResponse):
        return user

    student = get_student_by_id(db, student_id)
    return templates.TemplateResponse(
        request=request,
        name="student_edit.html",
        context={"student": student}
    )


@router.post("/students/{student_id}/edit", response_class=RedirectResponse)
def student_edit(
        student_id: int,
        request: Request,
        db: Session = Depends(get_db),
        inf_score: int = Form(),
        ma_score: int = Form(),
        history_score: int = Form(),
):
    user = require_user(db, request)
    if isinstance(user, RedirectResponse):
        return user

    student_data = {
        "inf_score": inf_score,
        "ma_score": ma_score,
        "history_score": history_score,
    }
    update_student_by_id(db, student_id, student_data)

    return RedirectResponse(
        "/students/{id}/edit".format(id=student_id),
        status_code=302,
    )



@router.get("/students", response_class=HTMLResponse)
def students_info(
        request: Request,
        db: Session = Depends(get_db),
):
    user = require_user(db, request)
    if isinstance(user, RedirectResponse):
        return user
    students = db.scalars(select(Students).order_by(Students.id)).all()
    return templates.TemplateResponse(
        request=request,
        name="students.html",
        context={"students": students}
    )

@router.get("/stat", response_class=HTMLResponse)
def stat_page(
        request: Request,
        db: Session = Depends(get_db),
):
    user = require_user(db, request)
    if isinstance(user, RedirectResponse):
        return user

    stats = get_student_stats(db)
    return templates.TemplateResponse(
        request=request,
        name="stat.html",
        context={"stats": stats}
    )
