import psycopg2
import os

# PostgreSQL connection
connection = psycopg2.connect(
    host="localhost",
    database="order_pipeline",
    user="postgres",
    password="jess@d1",
    port=5432
)

cursor = connection.cursor()

# File to remember the last processed order
STATE_FILE = os.path.join(
    os.path.dirname(__file__),
    "last_order_id.txt"
)

# Read last processed order ID
if os.path.exists(STATE_FILE):
    with open(STATE_FILE, "r") as file:
        last_order_id = int(file.read().strip())
else:
    last_order_id = 0

# Extract only new orders
cursor.execute("""
    SELECT
        order_id,
        product_id,
        customer_id,
        quantity,
        order_status,
        order_time
    FROM orders
    WHERE order_id > %s
    ORDER BY order_id
""", (last_order_id,))

orders = cursor.fetchall()

print(f"Found {len(orders)} new orders")

# Print extracted orders
for order in orders:
    print(order)

# Update last processed order ID
if orders:
    last_order_id = orders[-1][0]

    with open(STATE_FILE, "w") as file:
        file.write(str(last_order_id))

print(f"Last processed order ID: {last_order_id}")

cursor.close()
connection.close()