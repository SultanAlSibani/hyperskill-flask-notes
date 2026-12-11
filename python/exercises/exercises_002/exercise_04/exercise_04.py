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
    for counter in range(len(orders['orders'])):
        if orders['orders'][counter]['total'] > 5000:
            print(f"""#{orders['orders'][counter]['order_id']} {orders['orders'][counter]['product']} x{orders['orders'][counter]['quantity']}: {orders['orders'][counter]['total']} {CURRENCY} ({orders['orders'][counter]['status']})""")
            print("  ^ large order")

        else:
            print(f"""#{orders['orders'][counter]['order_id']} {orders['orders'][counter]['product']} x{orders['orders'][counter]['quantity']}: {orders['orders'][counter]['total']} {CURRENCY} ({orders['orders'][counter]['status']})""")
            if orders['orders'][counter]['status'] == "cancelled":
                cancelled_orders += 1
        if orders['orders'][counter]['status'] == "paid":
            paid_orders += 1
            paid_revenue += orders['orders'][counter]['total']
        if orders['orders'][counter]['total'] > largest_paid_revenue:
            largest_paid_revenue = orders['orders'][counter]['total']
            largest_paid_id = orders['orders'][counter]['order_id']

    avg_paid_revenue = round(paid_revenue / paid_orders)
    print(f"Paid orders: {paid_orders}")
    print(f"Cancelled orders: {cancelled_orders}")
    print(f"Paid revenue: {paid_revenue}")
    print(f"Largest paid order: #{largest_paid_id} ({largest_paid_revenue} {CURRENCY})")
    print(f"Average paid order: {avg_paid_revenue} {CURRENCY}")

