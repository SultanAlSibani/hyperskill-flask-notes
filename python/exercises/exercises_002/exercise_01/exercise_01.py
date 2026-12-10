import json

new_order = '{"order_id": 1042, "customer": "Faris", "items": {"Dates": 3, "Honey": 2}}'
new_order_dict = json.loads(new_order)

print(f"{type(new_order_dict)}")
print(f"Order {new_order_dict['order_id']} for {new_order_dict['customer']}")
print(f"Dates ordered: {new_order_dict['items']['Dates']}")

new_order_dict['customer'] = "Faris Juma"
new_order_dict["status"] = "received"
order_str = json.dumps(new_order_dict, indent=2)

print(f"{order_str}\n{type(order_str)}")