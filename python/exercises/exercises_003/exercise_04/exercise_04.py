#Imports
from exercises.exercises_003.exercise_04.order import Order
from exercises.exercises_003.exercise_03.shop.product import Product
from pathlib import Path
import json

orders_list = []

#Initializing orders
dates = Product("Dates", 1500)
honey = Product("Honey", 2800)
frankincense = Product("Frankincense", 4500)
order_01 = Order(dates, 3)
order_02 = Order(honey, 2)
order_02.mark_paid()
order_03 = Order(frankincense, 1)

for order in Order.all_orders:
    #Looping over orders to print order details and
    #adding new order dictionary to a list.
    order.get_info()
    orders_list.append(order.to_dict())

#Initializing a dictionary of orders
orders_dict = {"orders": orders_list}
#Creates a file path for the orders json
orders_file = Path(__file__).parent / "orders.json"
#Saving orders dictionary to a json file
with open(orders_file,"w") as json_file:
   json.dump(orders_dict, json_file)
#Notifying if the order is saved onto a file
print(f"Saved {len(orders_list)} orders")
#Reading json file of orders and checking if the file matches 
#the local order dictionary.
with open(orders_file, "r") as json_file:
    orders_dict_from_json = json.load(json_file)
print(f"File matches memory: {orders_dict_from_json == orders_dict}")