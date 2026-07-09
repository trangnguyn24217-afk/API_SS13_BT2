from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Đổi lại thông tin kết nối cho đúng với MySQL trên máy bạn
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:Son2006@127.0.0.1:3306/pet_boarding_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()

def get_database():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()