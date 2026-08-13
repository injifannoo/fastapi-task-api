from fastapi import APIRouter
from sqlalchemy.orm import Session
from fastapi import Depends
from app.services.task_service import get_tasks
from app.databases.database import get_db
router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/")
def get_task_endpoints(db: Session = Depends(get_db)
                       ):
    return get_tasks
