from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.databases.models import User


def user_create(db: Session, user):
    db_user = User(
        name=user.name,
        email=user.email,
        password=user.password
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def get_users(db: Session):
    return db.query(User).all()


def get_user(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


def update_user(db: Session, user_id: int, updated_user):
    user = get_user(db, user_id)

    user.name = updated_user.name
    user.email = updated_user.email
    user.password = updated_user.password

    db.commit()
    db.refresh(user)

    return user


def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)

    db.delete(user)
    db.commit()
