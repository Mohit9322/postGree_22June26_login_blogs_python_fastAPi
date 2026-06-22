from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# DATABASE_URL = "postgresql://username:password@localhost/blogdb"
# DATABASE_URL = "postgresql://postgres@localhost/blogdb"

# to this (your mac username, no password needed)
# DATABASE_URL = "postgresql://mohit.tyagi2@localhost/fastapi_db"
DATABASE_URL = "postgresql://mohit.tyagi2@localhost/blogdb"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()