from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime
from app.db import Base
class Task(Base):
    __tablename__="tasks"
    id=Column(Integer,primary_key=True)
    title=Column(String,nullable=False)
    done=Column(Boolean,default=False)
    created_at=Column(DateTime,default=datetime.now)

    def __repr__(self):
        return f"<Task id={self.id} title={self.title!r} done={self.done}>"