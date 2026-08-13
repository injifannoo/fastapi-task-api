from fastapi import FastAPI
from app.routers import tasks, users

app = FastAPI(
    title="Task Management API",
    version="1.0.0",

)

app.include_router(users.router, prefix="/api/v1")
app.include_router(tasks.router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "message": "Task Management API"
    }
