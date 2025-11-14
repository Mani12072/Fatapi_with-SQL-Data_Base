from sqlmodel import SQLModel,Session,create_engine

DARABASE_URL="sqlite:///./users.db"
engine=create_engine(DARABASE_URL,echo=True)

def create_db_and_table():
    from models import Users
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
