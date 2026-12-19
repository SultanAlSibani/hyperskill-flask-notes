from shop.product import Product
from shop.catalog import find_price

for product in Product.all_products:
    product.get_info()
    
for product in Product.all_products:
    if product.name == "Dates":
        print(f"Dates x3 with VAT: {product.total_for(3)}")

print(f'find_price("Honey"): {find_price('Honey')}')
print(f'find_price("Saffron"): {find_price('Saffron')}')
