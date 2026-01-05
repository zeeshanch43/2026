
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="postgresql://postgres:1234567890-=@localhost:5432/products_db"

engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False , bind=engine)
