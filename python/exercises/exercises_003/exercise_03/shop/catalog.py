from exercises.exercises_003.exercise_03.shop.product import Product
dates = Product("Dates", 1500)
honey = Product("Honey", 2800)
frankincense = Product("Frankincense", 4500)

def find_price(name):
    is_found = False
    for product in Product.all_products:
        if product.name == name:
            is_found = True
            output = product.price
    if is_found == False:
        output = 0
    return output
if __name__ == "__main__":
    print(find_price("Honey"))