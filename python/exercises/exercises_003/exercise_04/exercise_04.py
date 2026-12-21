#Imports
from order import Order
from pathlib import Path
import json
from exercises.exercises_003.exercise_03.shop.catalog import dates, honey, frankincense

#Creates a file path for the orders json
orders_file = Path(__file__).parent / "orders.json"
orders_list = []

#Initializing orders
order_01 = Order(dates, 3)
order_02 = Order(honey, 2)
order_02.mark_paid()
order_03 = Order(frankincense, 1)

for order in Order.all_orders:
    """
    Looping over orders to print order details and
    adding new order dictionary to a list.
    """
    print(order.get_info())
    orders_list.append(order.to_dict())

#Initialziing a dictionary of orders
orders_dict = {"Orders": orders_list}
#Saving orders dictionary to a json file
with open(Path(__file__).parent/"orders.json","w") as json_file:
   json.dump(orders_dict, json_file)
#Notifying if the order is saved onto a file
print(f"Saved {len(orders_list)} order (s)")
"""
Reading json file of orders and checking if the file matches 
the local order dictionary.
"""
with open(orders_file, "r") as json_file:
    orders_dict_from_json = json.load(json_file)
print(f"File matches memory: {orders_dict_from_json == orders_dict}")