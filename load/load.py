import psycopg2

connection = psycopg2.connect(
    host="localhost",
    database="order_pipeline",
    user="postgres",
    password="jess@d1",
    port=5432
)

cursor = connection.cursor()

cursor.execute("""
    SELECT order_id, product_id, customer_id,
           quantity, order_status, order_time
    FROM orders
    ORDER BY order_id
    LIMIT 10
""")

orders = cursor.fetchall()

for order in orders:
    cursor.execute("""
        INSERT INTO orders_history
        (order_id, product_id, customer_id, quantity, order_status, order_time)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT (order_id) DO NOTHING
    """, order)

connection.commit()

print(f"Loaded {len(orders)} orders into orders_history")

cursor.close()
connection.close()