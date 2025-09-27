from typing import List

from sqlalchemy import Column, Integer, String, ForeignKey

from models.database import Base, Session
from models.user import User
from models.products import Product, UserProduct, add_user_product_relation
from models.exceptions import UserNotExistsException, OrderNotExistsException


class Order(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True)
    cost = Column(Integer)
    composition = Column(String)
    user_id = Column(Integer, ForeignKey('users.id'))

    def __repr__(self) -> str:
        return f"<Orders(id={self.id}, cost={self.cost}, composition={self.composition}), user={self.user_id}>"


def add_order(user_id: int, composition: list[int]) -> int:
    session = Session()

    user = session.query(User).filter_by(id=user_id).first()
    if user:
        products = session.query(Product).filter(Product.id.in_(composition)).all()

        composition = ""
        cost = 0
        for product in products:
            add_user_product_relation(user.id, product.id)
            composition += f"{product.name}, "
            cost += product.price
        composition = composition[:-2]

        new_order = Order(cost=cost, composition=composition, user_id=user_id)
        session.add(new_order)
        session.commit()
        order_id = new_order.id
        session.close()
        return order_id
    else:
        session.close()
        raise UserNotExistsException


def get_all_user_orders(user_id: int) -> List[Order]:
    session = Session()
    user = session.query(User).filter_by(id=user_id).first()

    if user:
        orders = list(user.orders)
        session.close()
        return orders
    else:
        session.close()
        raise UserNotExistsException


def get_users_products(user_id: int) -> list[Product]:
    session = Session()
    user = session.query(User).filter_by(id=user_id).first()

    if user:
        products: list[Product] = []
        user_products = session.query(UserProduct).filter_by(user_id=user_id).all()

        for user_product in user_products:
            pass
            product = session.query(Product).filter_by(id=user_product.product_id).first()
            products.append(product)
        products = list(set(products))

        return products
    else:
        raise UserNotExistsException


def delete_order(order_id: int) -> None:
    session = Session()

    order = session.query(Order).filter_by(id=order_id).first()
    if order:
        session.delete(order)
        session.commit()
        session.close()
    else:
        session.close()
        raise OrderNotExistsException
