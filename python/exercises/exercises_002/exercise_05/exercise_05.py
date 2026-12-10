from pathlib import Path

products = [{"order_id": 1001, "product": "Dates", "Quantity":3}]

print(len(products))

product = input("Product (blank to finish): ")
quantity = input("Quantity: ")
for order_id in range(1000, (1001 + len(products)), 1):
    print(order_id)