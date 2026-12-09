import math
from .. import config
def line_subtotal(price, quantity):
    return price * quantity
    
def line_vat(subtotal):
    return math.floor(subtotal * 0.05)

def line_total(price, quanity):
    subtotal = line_subtotal(price, quanity)
    vat = line_vat(subtotal)
    return f"{subtotal + vat} {config.CURRENCY}"

if __name__ == "__main__":
    print(f"{line_total(1500, 3)}")