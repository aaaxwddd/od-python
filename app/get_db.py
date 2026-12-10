from fastapi import FastAPI,Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db import Base,engine,SessionLocal
from app.models import Task

Base.metadata.creat_all(engine)

app=FastAPI(title="任务管理API")

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close

@app.get("/tasks")
def list_tasks(db:Session=Depends(get_db)):
    return[{"id":t.id,"title":t.title,"done":t.done} for t in db.scalars(select(Task)).all()]

@app.post("/tasks")
def list_tasks(db:Session=Depends(get_db)):
    t=Task(title=title)
    db.add(t)
    db.commit()
    db.refresh(t)
    return {"id":t.id,"title":t.title}