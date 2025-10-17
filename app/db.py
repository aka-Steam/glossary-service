from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from .config import settings


# For SQLite, check_same_thread=False is required for using the same connection in different threads (e.g., FastAPI workers)
engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False} if settings.database_url.startswith("sqlite") else {},
    future=True,
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


