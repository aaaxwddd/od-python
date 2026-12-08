from fastapi import FastAPI

app=FastAPI(title="任务管理 API")

@app.get("/health")
def health():
    return{"status":"ok"}
