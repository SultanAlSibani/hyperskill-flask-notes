from order import Order
from pathlib import Path
import json
from exercises.exercises_003.exercise_03.shop.catalog import dates, honey, frankincense

orders_file = Path(__file__).parent / "orders.json"
orders_list = []

order_01 = Order(dates, 3)
order_02 = Order(honey, 2)
order_02.mark_paid()
order_03 = Order(frankincense, 1)

for order in Order.all_orders:
    print(order.get_info())
    orders_list.append(order.to_dict())

orders_dict = {"Orders": orders_list}
print(f"Saved {len(orders_list)} order (s)")
with open(Path(__file__).parent/"orders.json","w") as json_file:
   json.dump(orders_dict, json_file)

with open(orders_file, "r") as json_file:
    orders_dict_from_json = json.load(json_file)
print(f"File matches memory: {orders_dict_from_json == orders_dict}")