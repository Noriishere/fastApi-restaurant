from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config.config import settings

DATABASE_URL = (
    f"mysql+pymysql://{settings.DB_USERNAME}:"
    f"{settings.DB_PASSWORD}"
    f"@{settings.DB_HOST}:"
    f"{settings.DB_PORT}/"
    f"{settings.DB_DATABASE}"
)

engine = create_engine(
    DATABASE_URL
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

print("Database connected")