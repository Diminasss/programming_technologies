from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


database_url = 'sqlite:///database.sqlite'

engine = create_engine(database_url, echo=False)
Session = sessionmaker(bind=engine)

Base = declarative_base()


def create_database():
    Base.metadata.create_all(engine)
