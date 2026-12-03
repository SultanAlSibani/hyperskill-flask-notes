from . import validate
from .. import config

def create_order(amount):
    if validate.is_valid(amount):
        print(f"Order created: {amount} {config.CURRENCY}")
    else:
        print("Invalid amount")