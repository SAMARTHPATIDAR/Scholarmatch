# db/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import MYSQL
import urllib.parse

# Build DB URL
user = MYSQL["user"]
password = urllib.parse.quote_plus(MYSQL["password"])
host = MYSQL["host"]
port = MYSQL["port"]
db = MYSQL["database"]

DB_URL = f"mysql+pymysql://{user}:{password}@{host}:{port}/{db}"

engine = create_engine(DB_URL, echo=False, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
