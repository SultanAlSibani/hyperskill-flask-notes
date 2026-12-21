from exercises.exercises_003.exercise_03.shop.catalog import Product
from exercises.exercises_003.exercise_04.order import Order
from exercises.exercises_003.exercise_03.shop.catalog import find_price
from pathlib import Path
import json
import string

data = []
orders_list = []
orders_dict = {}
while True:
    order_line = input("Quick order (blank to finish): ").split(",")
    if order_line[0] == "":
        break
    else:
        for order in order_line:
            data = order.split(":")
            try:
                product_name = data[0]
                quantity = int(data[1])
            except ValueError:
                print(f"Bad entry: {product_name}:{data[1]}")
            else:
                product_name = string.capwords(data[0])
                is_found = False
                for product in Product.all_products:
                    if product.name == product_name:
                        is_found = True
                        new_order = Order(product, quantity)
                        print(new_order.get_more_info())
                if is_found == False:
                    print(f"Unknown product: {data[0]}")
if len(Order.all_orders) == 0:
    print("No orders entered.")
else:
    total = 0
    paid = 0
    pending = 0
    answer = input("Pay now? (yes/no): ").strip().lower()
    if answer.startswith("y"):
        for order in Order.all_orders:
            order.mark_paid()
            paid += 1
            total += order.total()
    else:
        for order in Order.all_orders:
            pending += 1

    for order in Order.all_orders:
        orders_list.append(order.to_dict())

    orders_dict = {"Orders": orders_list}
    orders_file = Path(__file__).parent / "orders.json"

    with open(Path(__file__).parent/"orders.json","w") as json_file:
        json.dump(orders_dict, json_file)
    print(f"Saved {len(Order.all_orders)} orders ({paid} paid, {pending} pending)")
    print(f"Revenue (paid): {total} OMR")

    with open(orders_file, "r") as json_file:
        orders_dict_from_json = json.load(json_file)
    print(f"File matches memory: {orders_dict_from_json == orders_dict}")

