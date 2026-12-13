from decimal import Decimal
import os
import random
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")  # settings yo'lingizni tekshiring
django.setup()

from django.contrib.auth import get_user_model
from django.db import transaction

from apps.products.models import Article, Order, OrderItem, Product

User = get_user_model()


@transaction.atomic
def run_seed(count=100):
    existing_usernames = set(User.objects.values_list("username", flat=True))
    users_to_create = []
    for i in range(1, count + 1):
        username = f"user_{i:03d}"
        if username not in existing_usernames:
            u = User(username=username, email=f"user_{i:03d}@example.com")
            u.set_password("Password123!")
            users_to_create.append(u)
    User.objects.bulk_create(users_to_create)
    users = list(User.objects.filter(username__startswith="user_"))

    existing_products = set(Product.objects.values_list("name", flat=True))
    products_to_create = []
    for i in range(1, count + 1):
        name = f"Product #{i:03d}"
        if name not in existing_products:
            products_to_create.append(
                Product(
                    name=name,
                    price=Decimal(f"{random.randint(10, 1500)}.{random.choice(['00', '50', '99'])}"),
                    is_active=(i % 10 != 0),
                )
            )
    Product.objects.bulk_create(products_to_create)
    products = list(Product.objects.filter(name__startswith="Product #"))

    existing_orders = set(Order.objects.values_list("name", flat=True))
    orders_to_create = []
    for i in range(1, count + 1):
        name = f"ORD-{i:04d}"
        if name not in existing_orders:
            orders_to_create.append(
                Order(
                    name=name,
                    user=random.choice(users),
                )
            )
    Order.objects.bulk_create(orders_to_create)
    orders = list(Order.objects.filter(name__startswith="ORD-"))

    existing_item_count = OrderItem.objects.count()
    items_to_create = []
    for i in range(existing_item_count, count):
        items_to_create.append(
            OrderItem(
                order=orders[i % len(orders)],
                product=random.choice(products),
                quantity=random.randint(1, 5),
            )
        )
    OrderItem.objects.bulk_create(items_to_create)

    existing_articles = set(Article.objects.values_list("name", flat=True))
    articles_to_create = []
    for i in range(1, count + 1):
        name = f"Article #{i:03d}: Django va DRF amaliyoti"
        if name not in existing_articles:
            articles_to_create.append(
                Article(
                    name=name,
                    owner=random.choice(users),
                    description=f"Bu {i}-sonli test maqola matni." if i % 5 != 0 else None,
                    photo=None,
                    is_active=(i % 8 != 0),
                )
            )
    Article.objects.bulk_create(articles_to_create)

    print(
        f"Tayyor! Jami: Users={User.objects.count()}, Products={Product.objects.count()}, "
        f"Orders={Order.objects.count()}, OrderItems={OrderItem.objects.count()}, "
        f"Articles={Article.objects.count()}"
    )


if __name__ == "__main__":
    run_seed(100)