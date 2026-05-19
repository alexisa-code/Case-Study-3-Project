from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///healthtrack.db"  

# Create the engine
engine = create_engine(
    DATABASE_URL,
    echo=False,          
    future=True
)

# Base class for all models
Base = declarative_base()

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)