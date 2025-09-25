from sqlmodel import create_engine, Session, SQLModel
import os

sqlite_file_name = "train.db"
sqlite_url = f"sqlite:///{os.path.abspath(sqlite_file_name)}"

engine = create_engine(sqlite_url, echo=True)


def init_db():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
