from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from set import Base


SQLALCHEMY_DATABASE_URL = "sqlite:///crowhill.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False,bind=engine)

Base.metadata.create_all(engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()