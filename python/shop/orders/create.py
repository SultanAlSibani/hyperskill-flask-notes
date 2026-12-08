from . import validate
from .. import config

def create_order(line_number, amount):
    if validate.is_valid(amount):
        print(f"{line_number}. Order created: {amount} {config.CURRENCY}")
    else:
        print(f"{line_number}. Invalid amount")