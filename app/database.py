from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()
password = os.getenv("DB_PASSWORD")
DATABASE_URL = f"postgresql+psycopg://postgres:{password}@localhost:5432/booking_service"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()
    try: 
        yield db
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
