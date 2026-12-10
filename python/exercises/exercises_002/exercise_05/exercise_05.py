import json
from pathlib import Path
from exercises.exercises_002.exercise_03.shop.config import CURRENCY
products = []

orders_path = r"C:\Users\sulta\github\hyperskill-flask-notes\python\exercises\exercises_002\exercise_04\orders_sample.json"
with open(f"{orders_path}", "r") as json_file:
    orders = json.load(json_file)

while True:  
    product_name = input("Product (blank to finish): ").strip().capitalize()
    if product_name == "":
        break
    is_found = False
    for counter in range(len(orders['orders'])):
                if orders['orders'][counter]['product'] == product_name:
                    price_before = round(orders['orders'][counter]['total'] / orders['orders'][counter]['quantity'])
                    is_found = True
    if is_found == False:
          print("Unknown product")
    else:
        quantity = int(input("Quantity: "))

        price_before = 0
        price_after = 0
        order_id = 1001
        product_counter = 0
        
        
        price_after = quantity * price_before
        products.append({"order_id":order_id, "name": product_name, "quantity": quantity, "total_price": price_after})
        print(f"Order #{products[product_counter]['order_id']} created: {products[product_counter]['total_price']} {CURRENCY}")
        product_counter += 1
        order_id += 1