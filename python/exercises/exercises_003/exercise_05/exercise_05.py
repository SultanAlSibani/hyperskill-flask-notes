#Imports
from exercises.exercises_003.exercise_03.shop.catalog import Product
from exercises.exercises_003.exercise_04.order import Order
from exercises.exercises_003.exercise_03.shop.orders.validate import is_valid
from pathlib import Path
import json
import string

#Initialzing products
dates = Product("Dates", 1500)
honey = Product("Honey", 2800)
frankincense = Product("Frankincense", 4500)

#List that holds all the orders
orders_list = []
#Creates a loop
while True:
    #Takes an input string and splits it to parts and stored as a list
    order_line = input("Quick order (blank to finish): ").split(",")
    #If the first entry is blank, the loop breaks
    if order_line[0] == "":
        break
    else:
        #Loops over the split parts and splits each part into 
        #product's name and quantity. 
        for order in order_line:
            data = order.split(":")
            if len(data) != 2:
                print("Bad entry: Length should be exactly 2!")
            else:
                try:
                    product_name = data[0]
                    quantity = int(data[1])
                except ValueError:
                    # If a non number string is entered for quantity and error is thrown.
                    print(f"Bad entry: {product_name}:{data[1]}")
                else:
                    #Capitalizing the first letter of the product's name
                    product_name = string.capwords(data[0])
                    #Checks if quantity is above 0
                    # Loops over 'Product' list to check if the specified
                    # product's name is available in this list. 
                    # If available:
                    # - Sets the status to found
                    # - A new order with the product and quantity is set
                    # - Prints order details
                    # If not found:
                    # Prints unknown product.
                    if is_valid(quantity):
                        is_found = False
                        for product in Product.all_products:
                            if product.name == product_name:
                                is_found = True
                                new_order = Order(product, quantity)
                                print(new_order.get_more_info())
                        if not is_found:
                            print(f"Unknown product: {product_name}")
                    else:
                        print(f"Bad entry: {data[0]}:{data[1]} (quantity must be at least 1).")
#Prints a message if there are no orders made
if len(Order.all_orders) == 0:
    print("No orders entered.")
else:
    total = 0
    paid = 0
    pending = 0

    #Asks if the client needs to pay or not.
    #Loops over 'Product's list and checks.
    #If yes:
    #- Mark all orders as "paid"
    #- Sums all the orders' total
    #- Increases the "paid" counter by 1
    #If no:
    #- Increases the pending counter by 1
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
        #Adds all orders in the form of a dictionary into a list
        orders_list.append(order.to_dict())
    #Initializes a dictionary with the list of orders
    orders_dict = {"orders": orders_list}
    #Sets the file path for stored json
    orders_file = Path(__file__).parent / "orders.json"
    #Creates a new json file with the dictionay of orders
    with open(orders_file,"w") as json_file:
        json.dump(orders_dict, json_file)
    #Notifies the client that the order is saved onto a json file
    print(f"Saved {len(Order.all_orders)} orders ({paid} paid, {pending} pending)")
    print(f"Revenue (paid): {total} OMR")
    #Checks if the local dictionay of orders matches the json file
    with open(orders_file, "r") as json_file:
        orders_dict_from_json = json.load(json_file)
    print(f"File matches memory: {orders_dict_from_json == orders_dict}")

