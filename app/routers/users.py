from fastapi import APIRouter, status
from app.schemas.user import UserCreate, UserResponse, UserUpdate
from app.services.user_service import get_users, user_create, get_user, update_user, delete_user
from sqlalchemy.orm import Session
from fastapi import Depends
from app.databases.database import get_db

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
def get_user_endpoints(
    db: Session = Depends(get_db)
):
    return get_users(db)


@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    return get_user(db, user_id)


@router.post("/", response_model=UserResponse)
def create_user_endpoint(user: UserCreate,  db: Session = Depends(get_db)):
    return user_create(db, user)


@router.put("/{user_id}", response_model=UserResponse,
            status_code=status.HTTP_200_OK)
def update_user_endpoint(user_id: int, user: UserUpdate, db: Session = Depends(get_db)):
    return update_user(db, user_id, user)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_endpoint(user_id: int, db: Session = Depends(get_db)):
    return delete_user(db, user_id)
