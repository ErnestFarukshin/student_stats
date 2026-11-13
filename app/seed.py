from sqlalchemy import select, func

from app.database import Base, engine, SessionLocal
from app.models.students import Students

DEFAULT_USERS = [
        ("Kirill", 88, 90, 95),
        ("Bulat", 90, 93, 87),
        ("Leyla", 91, 89, 90),
        ("Aliya", 95, 87, 100),
        ("Aleksey", 86, 86, 86)
]

def init_db():
    Base.metadata.create_all(engine)

    with SessionLocal() as db:
        if db.scalar(select(func.count()).select_from(Students)) == 0:
                for name, inf, ma, history in DEFAULT_USERS:
                    db.add(Students(name=name, inf_score=inf, ma_score=ma, history_score=history))

        db.commit()