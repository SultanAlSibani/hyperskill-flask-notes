#Imports
from exercises.exercises_003.exercise_03.shop.product import Product
from exercises.exercises_003.exercise_03.shop.catalog import find_price

dates = Product("Dates", 1500)
honey = Product("Honey", 2800)
frankincense = Product("Frankincense", 4500)

for product in Product.all_products:
    #loops over Product's list to print products' names and prices
    product.get_info()

for product in Product.all_products:
    """
    Looping over products list to get the price
    of a specific product.
    """
    if product.name == "Dates":
        print(f"Dates x3 with VAT: {product.total_for(3)}")
#Finding the price of a specific product
print(f"find_price('Honey'): {find_price('Honey')}")
print(f"find_price('Saffron'): {find_price('Saffron')}")
