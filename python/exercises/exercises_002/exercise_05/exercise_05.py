import json
from pathlib import Path
import string
from exercises.exercises_002.exercise_03.shop.orders import validate
from exercises.exercises_002.exercise_03.shop.catalog import find_price
from exercises.exercises_002.exercise_03.shop.orders import pricing
from exercises.exercises_002.exercise_03.shop.config import CURRENCY

orders_file = Path(__file__).parent / "orders.json"

products = []
order_id = 1001
revenue = 0

while True:
    price = 0
    total = 0
    product_name = string.capwords(input("Product (blank to finish): ").strip())
    if product_name == "":
        break
    price = find_price(product_name)
    if validate.is_valid(price) == False:
        print("Unknown product")
        continue

    quantity = int(input("Quantity: "))
    if validate.is_valid_quantity(quantity) == False:
        print("Invalid quantity")
        continue
    total = pricing.line_total(price, quantity)
    revenue += total
    products.append({"order_id":order_id, "product": product_name, "quantity": quantity, "total": total, "status": "paid"})
    print(f"Order #{order_id} created: {total} {CURRENCY}")
    order_id += 1

products_dict = {"orders": products}

if len(products) == 0:
     print("No orders entered.")
else:
    with open(orders_file, "w") as json_file:
            json.dump(products_dict, json_file)
    print(f"Saved {len(products)} order(s) to orders.json")
    print(f"Revenue: {revenue} {CURRENCY}")
    with open(orders_file, "r") as json_file:
        orders_dict_from_json = json.load(json_file)
    print(f"File matches memory: {orders_dict_from_json == products_dict}")

