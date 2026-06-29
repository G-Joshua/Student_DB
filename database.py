from sqlalchemy import create_engine, text
from sqlalchemy.orm import declarative_base, sessionmaker
import pymysql

MYSQL_USER = "root"
MYSQL_PASSWORD = "rootpassword"
MYSQL_HOST = "localhost"
MYSQL_PORT = "3306"

DATABASE_NAME = "student_db"

temp_engine = create_engine(
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}"
)

with temp_engine.connect() as conn:
    conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {DATABASE_NAME}"))
    conn.commit()

DATABASE_URL = (
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}"
    f"@{MYSQL_HOST}:{MYSQL_PORT}/{DATABASE_NAME}"
)

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()