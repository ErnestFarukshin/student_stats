from app.db import students

def get_student_by_id(id: int):
    for student in students:
        if student.id == id:
            return student
    return None