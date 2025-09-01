from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine
from app.config import *

Base = declarative_base()
engine = create_engine(settings.SQLALCHEMY_DATABASE_URI)
SessionLocal = sessionmaker(bind = engine, autoflush=False, autocommit = False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


