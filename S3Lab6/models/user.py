from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from models.database import Base, Session
from models.exceptions import UserNotExistsException


class User(Base):

    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    surname = Column(String)
    name = Column(String)
    patronymic = Column(String)
    age = Column(Integer)
    address = Column(String)
    orders = relationship("Order", backref="user", cascade="all, delete-orphan")

    def __repr__(self):
        return f"{self.id} {self.surname} {self.name} {self.patronymic} {self.age} {self.address} {self.orders}"


def add_user(surname: str, name: str, patronymic: str, age: int, address: str):
    session = Session()

    user = User(surname=surname, name=name, patronymic=patronymic, age=age, address=address)

    session.add(user)

    session.commit()
    user_id = user.id
    session.close()

    return user_id


def delete_user(user_id: int) -> None:
    session = Session()

    user = session.query(User).filter_by(id=user_id).first()
    if user:
        session.delete(user)
        session.commit()
        session.close()
    else:
        raise UserNotExistsException
