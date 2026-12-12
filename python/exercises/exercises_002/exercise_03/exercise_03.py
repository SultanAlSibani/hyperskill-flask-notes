from shop.orders import validate
from shop.catalog import find_price
from shop.orders.pricing import line_total
from shop.config import CURRENCY

def show_order_line(name, quantity):
    price = find_price(name)
    if validate.is_valid(price):
        if validate.is_valid_quantity(quantity) == True:
            print(f"{name} x{quantity}: {line_total(price, quantity)} {CURRENCY}")
        else:
                print(f"Invalid quantity: {quantity}") 
    else:
         print(f"Unknown product: {name}")
show_order_line("Dates", 3)
show_order_line("Honey", 2)
show_order_line("Saffron", 1)
show_order_line("Dates", 0)