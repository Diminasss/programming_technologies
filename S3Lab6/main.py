from faker import Faker
from random import randint
from time import time

from models.database import create_database
from models.user import add_user, delete_user
from models.order import add_order, get_all_user_orders, get_users_products
from models.products import add_product, add_user_product_relation

create_database()
faker: Faker = Faker("ru_RU")
users = [(faker.first_name(), faker.last_name(), faker.middle_name(), randint(18, 99), faker.address()) for x in range(1000)]

timer1 = time()
for user in users:
    add_user(*user)
timer2 = time() - timer1
print("Добавление 1000 пользователей", timer2)

for name, price in [("Батон", 100), ("Чиабатта", 120), ("Сочень с творогом", 60)]:
    add_product(name, price)

user_ids = [randint(1, 1000) for x in range(1000)]
order_ids = []
for x in range(1000):
    y = randint(1, 3)
    order = []
    for z in range(y):
        order.append(randint(1, 3))
    order_ids.append(order)

timer1 = time()
for x in range(1000):
    add_order(user_ids[x], order_ids[x])
timer2 = time() - timer1
print("Добавление 1000 заказов длиной от 1 до 3", timer2)

timer1 = time()
for x in range(1, 1001):
    delete_user(x)
timer2 = time() - timer1
print("Удаление пользователей", timer2)
