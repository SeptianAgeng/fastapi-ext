import os
from sqlmodel import SQLModel, Session, Field, create_engine
from typing import Optional
from dotenv import load_dotenv


load_dotenv (override = True)
engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///./test.db"))

def get_db_session():
    with Session(engine) as session:
        yield session


class Note(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    title: str = Field(default="")
    content: Optional[str] = Field  (default="")

    