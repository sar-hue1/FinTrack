import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

load_dotenv() #-----------> reads the .env file

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL) #---------> creates the connection interface for postgreSQL

SessionLocal = sessionmaker( #---------> creates database sessions : A session is like a temporary conversation between our application and PostgreSQL.
    autocommit=False,
    autoflush=False,
    bind=engine
)

class Base(DeclarativeBase): #---------> parent
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
