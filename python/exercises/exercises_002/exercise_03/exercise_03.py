from shop.orders import validate
from shop.catalog import find_price
from shop.orders.pricing import line_total

def show_order_line(name, quantity):
    price = find_price(name)
    if price == 0:
        print(f"Unknown product: {name}")
    else:
        if validate.is_valid(quantity) == True and validate.is_valid_quantity(quantity) == True:
            print(f"{name} x{quantity}: {line_total(price, quantity)}")
        else:
            print(f"Invalid quantity: {quantity}")

show_order_line("Dates", 3)
show_order_line("Honey", 2)
show_order_line("Saffron", 1)
show_order_line("Dates", 0)