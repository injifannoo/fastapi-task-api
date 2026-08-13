from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.databases.models import Base
from app.core.config import settings

engine = create_engine(settings.database_url)

SessionLocal = sessionmaker(
    autoflush=False,
    bind=engine

)

# Base.metadata.create_all(
#     bind=engine
# )


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close
