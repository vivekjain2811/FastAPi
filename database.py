from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
database_url="sqlite:///./items.db"
engine=create_engine(database_url,connect_args={"check_same_thread":False})
sessionLocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)
def get_db():
    db=sessionLocal()
    try:
        yield db
    finally:
        db.close()
