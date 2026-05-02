import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


# Nota que usamos 'cactus_db' como host, no 'localhost' ni '127.0.0.1'
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:1234@cactus_db:5432/cactus_db")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

engine = create_engine(DATABASE_URL)

Base = declarative_base()

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)