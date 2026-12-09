import json
from ...exercises_002.exercise_03.shop.config import CURRENCY

with open(r"exercises\exercises_002\exercise_04\orders_sample.json", "r") as json_file:
    orders = json.load(json_file)
    for counter in range(len(orders['orders'])):
        print(f"""#{orders['orders'][counter]['order_id']} {orders['orders'][counter]['product']} x{orders['orders'][counter]['quantity']}: {orders['orders'][counter]['total']} {CURRENCY} ({orders['orders'][counter]['status']})""")
