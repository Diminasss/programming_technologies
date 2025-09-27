import unittest
from faker import Faker

from models.database import create_database, Session, Base, engine
from models.user import add_user, delete_user, User
from models.order import add_order, get_all_user_orders, get_users_products, Order
from models.products import add_product, add_user_product_relation, Product, UserProduct
from models.exceptions import UserNotExistsException


class TestDB(unittest.TestCase):
    def setUp(self):
        create_database()
        self.session = Session()

    def tearDown(self):
        self.session.close()
        Base.metadata.drop_all(bind=engine)

    def test_add_user(self):
        user_id = add_user("Иванов", "Иван", "Иванович", 30, "ул. Пушкина, 1")
        user = self.session.query(User).filter_by(id=user_id).first()
        self.assertIsNotNone(user)
        self.assertEqual(user.surname, "Иванов")
        self.assertEqual(user.name, "Иван")
        self.assertEqual(user.patronymic, "Иванович")
        self.assertEqual(user.age, 30)
        self.assertEqual(user.address, "ул. Пушкина, 1")
        delete_user(user_id)

    def test_add_product(self):
        product_id = add_product("Батон", 100)
        product = self.session.query(Product).filter_by(id=product_id).first()
        self.assertIsNotNone(product)
        self.assertEqual(product.name, "Батон")
        self.assertEqual(product.price, 100)

        product_id = add_product("Чиабатта", 120)
        product = self.session.query(Product).filter_by(id=product_id).first()
        self.assertIsNotNone(product)
        self.assertEqual(product.name, "Чиабатта")
        self.assertEqual(product.price, 120)

        product_id = add_product("Сочень с творогом", 60)
        product = self.session.query(Product).filter_by(id=product_id).first()
        self.assertIsNotNone(product)
        self.assertEqual(product.name, "Сочень с творогом")
        self.assertEqual(product.price, 60)

    def test_delete_user(self):
        # Добавляем нового пользователя
        user_id = add_user("Петров", "Пётр", "Петрович", 30, "ул. Ленина, 2")
        user = self.session.query(User).filter_by(id=user_id).first()
        self.assertIsNotNone(user)

        # Удаляем пользователя
        delete_user(user_id)
        user = self.session.query(User).filter_by(id=user_id).first()
        self.assertIsNone(user)

    def test_delete_user_not_exists(self):
        # Пытаемся удалить несуществующего пользователя
        with self.assertRaises(UserNotExistsException):
            delete_user(100)

    def test_add_order(self):
        # Добавляем пользователя
        self.user_id = add_user("Иванов", "Иван", "Иванович", 30, "ул. Пушкина, 1")
        self.user = self.session.query(User).filter_by(id=self.user_id).first()

        # Добавляем продукты
        self.product_ids = []
        self.products = []
        for name, price in [("Батон", 100), ("Чиабатта", 120), ("Сочень с творогом", 60)]:
            product_id = add_product(name, price)
            product = self.session.query(Product).filter_by(id=product_id).first()
            self.product_ids.append(product_id)
            self.products.append(product)

        # Добавляем заказ
        order_id = add_order(self.user_id, self.product_ids)
        order = self.session.query(Order).filter_by(id=order_id).first()
        self.assertIsNotNone(order)
        self.assertEqual(order.user_id, self.user_id)
        self.assertEqual(order.cost, sum(product.price for product in self.products))
        self.assertEqual(order.composition, ', '.join(product.name for product in self.products))

    def test_add_order_nonexistent_user(self):
        # Пытаемся добавить заказ несуществующему пользователю
        nonexistent_user_id = 100
        with self.assertRaises(UserNotExistsException):
            add_order(nonexistent_user_id, [1])

    def test_get_all_user_orders(self):
        # Добавляем пользователя
        self.user_id = add_user("Иванов", "Иван", "Иванович", 30, "ул. Пушкина, 1")
        self.user = self.session.query(User).filter_by(id=self.user_id).first()

        # Добавляем продукты
        self.product_ids = []
        self.products = []
        for name, price in [("Батон", 100), ("Чиабатта", 120), ("Сочень с творогом", 60)]:
            product_id = add_product(name, price)
            product = self.session.query(Product).filter_by(id=product_id).first()
            self.product_ids.append(product_id)
            self.products.append(product)

        # Добавляем заказы
        self.order_ids = []
        for i in range(3):
            order_id = add_order(self.user_id, self.product_ids)
            order = self.session.query(Order).filter_by(id=order_id).first()
            self.order_ids.append(order_id)

        # Получаем все заказы пользователя
        orders = get_all_user_orders(self.user_id)
        self.assertEqual(len(orders), 3)
        for order in orders:
            self.assertEqual(order.user_id, self.user_id)
            self.assertEqual(order.cost, sum(product.price for product in self.products))
            self.assertEqual(order.composition, ', '.join(product.name for product in self.products))

    def test_get_user_product(self):
        # Добавляем пользователя
        user_id = add_user("Иванов", "Иван", "Иванович", 30, "ул. Пушкина, 1")
        user = self.session.query(User).filter_by(id=user_id).first()

        # Добавляем продукты
        product_ids = []
        products = []
        for name, price in [("Батон", 100), ("Чиабатта", 120), ("Сочень с творогом", 60)]:
            product_id = add_product(name, price)
            product = self.session.query(Product).filter_by(id=product_id).first()
            product_ids.append(product_id)
            products.append(product)

        # Делаем заказ
        add_order(user_id, product_ids)

        # Получаем все продукты пользователя
        products = get_users_products(user_id)
        self.assertEqual(len(products), 3)
        for product in products:
            self.assertIn(product, products)

        products = self.session.query(UserProduct).filter_by(user_id=user_id).all()
        self.assertEqual(len(products), 3)

    def test_add_user_product_relation(self):
        # Добавляем пользователя
        user_id = add_user("Иванов", "Иван", "Иванович", 30, "ул. Пушкина, 1")
        for name, price in [("Батон", 100), ("Чиабатта", 120), ("Сочень с творогом", 60)]:
            add_product(name, price)

        # Добавляем связь пользователя с продуктом
        add_user_product_relation(user_id, 1)

        # Получаем все продукты пользователя
        products = get_users_products(user_id)
        self.assertEqual(len(products), 1)

        add_user_product_relation(user_id, 1)

        products = get_users_products(user_id)
        self.assertEqual(len(products), 1)

        add_user_product_relation(user_id, 3)

        products = get_users_products(user_id)
        self.assertEqual(len(products), 2)



if __name__ == '__main__':
    unittest.main()
