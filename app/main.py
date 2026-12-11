from fastapi import FastAPI,HTTPException
from pydantic imoport BaseModel,Filed
from app import store
app=FastAPI(title="任务管理 API")

class TaskIn(BaseModel):
    title:str=Field(min_length=1,max_length=50)

@app.get("/tasks")
def list_tasks(done:bool|None=None,limit:int=10,offset:int=0):
    items=list(store.task.values())
    if done is not None:
        items=[t for t in items if t["done"]==done]
    return items[offset:offset+limit]

@app.post("/tasks",status_code=201)
def create_task(body:TaskIn):
    tid=store.next_id()
    task={"id":tid,"title":body.title,"done":False}
    store.TASKS[tid]=task

@app.patch("/tasks/{task_id}")
def update_task(task_id:int,done:bool):
    task=store.TASKS.get(task_id)
    if task is None:
        raise HTTPException(status_code=404,detail="task not found")
    task["done"]=done
    return task

@app.delete("/tasks/{task_id}",status_code=204)
def delete_task(task_id:int):
    if task_id not in store.TASKS:
        raise HTTPException(status_code=404,detail="task not found")
    store.TASKS.pop(task_id)
@app.get("/health")
def health():
    return{"status":"ok"}
