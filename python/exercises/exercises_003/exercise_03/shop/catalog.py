from exercises.exercises_003.exercise_03.shop.product import Product

def find_price(name):
    #Finding the price of a product by its name and 
    #returning 0 if not found.
    is_found = False
    for product in Product.all_products:
        if product.name == name:
            is_found = True
            output = product.price
    if is_found == False:
        output = 0
    return output
if __name__ == "__main__":
    #Quick self-test when this file is run direclty
    honey = Product("Honey", 2800)
    print(find_price("Honey"))