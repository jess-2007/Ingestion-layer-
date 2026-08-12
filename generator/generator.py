import psycopg2
import random
import time

connection = psycopg2.connect(
    host="localhost",
    database="order_pipeline",
    user="postgres",
    password="jess@d1",
    port=5432
)

cursor = connection.cursor()

statuses = ["Pending", "Shipped", "Delivered", "Cancelled"]

while True:
    orders = []

    for _ in range(50):
        product_id = random.randint(1, 5)
        customer_id = random.randint(1000, 9999)
        quantity = random.randint(1, 5)
        status = random.choice(statuses)

        orders.append((
            product_id,
            customer_id,
            quantity,
            status
        ))

    cursor.executemany(
        """
        INSERT INTO orders
        (product_id, customer_id, quantity, order_status)
        VALUES (%s, %s, %s, %s)
        """,
        orders
    )

    connection.commit()

    print("Inserted 50 orders")

    time.sleep(1)