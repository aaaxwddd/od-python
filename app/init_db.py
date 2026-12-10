from app.db import Base,engine,SessionLocal
from app.models import Task
from sqlalchemy import select

Base.metadata.create_all(engine)
with SessionLocal() as s:
    if not s.scalars(select(Task)).first():
        s.add(Task(title="写README"))
        s.commit()
    print(s.scalars(select(Task)).all())