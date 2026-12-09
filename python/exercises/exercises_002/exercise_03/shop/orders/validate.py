def is_valid(amount):
    return amount > 0
def is_valid_quantity(quantity):
    if quantity >= 1 and quantity <= 50:
        return True
    else:
        return False