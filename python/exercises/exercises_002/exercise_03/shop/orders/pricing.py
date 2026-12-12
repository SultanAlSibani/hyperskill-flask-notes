import math
def line_subtotal(price, quantity):
    return price * quantity
    
def line_vat(subtotal):
    return (subtotal * 5 // 100)

def line_total(price, quantity):
    subtotal = line_subtotal(price, quantity)
    vat = line_vat(subtotal)
    return int(subtotal + vat)

if __name__ == "__main__":
    print(f"{line_total(1500, 3)}")