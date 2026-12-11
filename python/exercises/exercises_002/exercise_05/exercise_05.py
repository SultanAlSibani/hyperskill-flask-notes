import json
from pathlib import Path
from exercises.exercises_002.exercise_03.shop.config import CURRENCY

orders_file = Path(__file__).parent / "orders.json"
products_dict = {}
products = []

orders_path = r"C:\Users\sulta\github\hyperskill-flask-notes\python\exercises\exercises_002\exercise_04\orders_sample.json"
with open(f"{orders_path}", "r") as json_file:
    orders = json.load(json_file)

order_id = 1001
product_counter = 0
revenue = 0

while True:
    price_before = 0
    price_after = 0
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
        if quantity == 0:
             print("Invalid quality")
        else:
            price_after = quantity * price_before
            revenue += price_after
            products.append({"order_id":order_id, "product": product_name, "quantity": quantity, "total": price_after, "status": "paid"})
            print(f"Order #{products[product_counter]['order_id']} created: {products[product_counter]['total']} {CURRENCY}")
            product_counter += 1
            order_id += 1
products_dict["orders"] = products
if len(products) == 0:
     print("No orders entered.")
elif len(products) == 1:
    with open(orders_file, "w") as json_file:
        json.dump(products_dict, json_file)
    print(f"Saved {len(products)} order to orders.json")
    print(f"Revenue: {revenue} {CURRENCY}")
    print(f"File matches memory: ")
else:
    with open(orders_file, "w") as json_file:
            json.dump(products_dict, json_file)
    print(f"Saved {len(products)} orders to orders.json")
    print(f"Revenue: {revenue} {CURRENCY}")

with open(r"python\exercises\exercises_002\exercise_05\orders.json", "r") as json_file:
    orders_dict_from_json = json.load(json_file)
print(f"File matches memory: {orders_dict_from_json == products_dict}")
