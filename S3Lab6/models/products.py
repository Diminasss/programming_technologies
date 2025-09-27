from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from models.database import Base, Session


class UserProduct(Base):
    __tablename__ = 'user_products'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    product_id = Column(Integer, ForeignKey('products.id'))


class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Integer)
    users = relationship('User', secondary='user_products', backref='products')

    def __repr__(self) -> str:
        return f"id={self.id}, name={self.name}, price={self.price}"


def add_product(name: str, price: int) -> int:
    session = Session()
    product = Product(name=name, price=price)
    session.add(product)
    session.commit()
    product_id = product.id
    session.close()
    return product_id


def add_user_product_relation(user_id: int, product_id: int) -> None:
    session = Session()
    old_user_product = session.query(UserProduct).filter(UserProduct.product_id == product_id, UserProduct.user_id == user_id).first()
    if old_user_product:
        session.close()
    else:
        user_product = UserProduct(user_id=user_id, product_id=product_id)
        session.add(user_product)
        session.commit()
        session.close()
