import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://admin:admin123@localhost:5432/fastapi_db")

engine = create_engine(
    DATABASE_URL,
    echo=True,  # shows SQL logs
    pool_size=5,
    max_overflow=10
)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()