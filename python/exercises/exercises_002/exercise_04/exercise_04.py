import json
from pathlib import Path
from exercises.exercises_002.exercise_03.shop.config import CURRENCY

orders_path_001 = Path(__file__).parent / "orders_sample.json"
orders_path_002 = r"python\exercises\exercises_002\exercise_05\orders.json"
with open(f"{orders_path_001}", "r") as json_file:
    orders = json.load(json_file)

cancelled_orders = 0
paid_orders = 0
paid_revenue = 0
largest_paid_revenue = 0
largest_paid_id = 0
avg_paid_revenue = 0

if __name__ == "__main__":
    for order in (orders['orders']):
        if order['status'] == "cancelled":
            cancelled_orders += 1
        print(f"""#{order['order_id']} {order['product']} x{order['quantity']}: {order['total']} {CURRENCY} ({order['status']})""")
        
        if order['total'] > 5000:
            print("  ^ large order")   
        if order['status'] != "paid"
            continue
        if order['status'] == "paid":
            paid_orders += 1
            paid_revenue += order['total']
            if order['total'] > largest_paid_revenue:
                largest_paid_revenue = order['total']
                largest_paid_id = order['order_id']
        
    if paid_orders > 0:
        avg_paid_revenue = round(paid_revenue / paid_orders)
    print(f"Paid orders: {paid_orders}")
    print(f"Cancelled orders: {cancelled_orders}")
    print(f"Paid revenue: {paid_revenue} {CURRENCY}")
    print(f"Largest paid order: #{largest_paid_id} ({largest_paid_revenue} {CURRENCY})")
    print(f"Average paid order: {avg_paid_revenue} {CURRENCY}")

