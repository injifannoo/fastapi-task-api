from datetime import timedelta
import string
from time import time

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, DeclarativeBase, mapped_column


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )
    name: Mapped[str] = mapped_column(
        String(100)
    )
    email: Mapped[str] = mapped_column(
        String(100)
    )

    password: Mapped[str] = mapped_column(
        String(100)
    )


class Task(Base):
    __tablename__ = "tasks"

    task_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    task_name: Mapped[str] = mapped_column(
        String(100)
    )
    duration: Mapped[str] = mapped_column(
        String(100)
    )
