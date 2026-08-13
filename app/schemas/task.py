from sqlite3 import Time

from pydantic import BaseModel


class taskCreate(BaseModel):
    task_id: int
    task_name: str
    duration: Time


class taskResponse(BaseModel):
    task_id: int
    task_name: str
    duration: Time
