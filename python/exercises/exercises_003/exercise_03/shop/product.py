class Product:
    #Class attributes
    vat_percent = 5
    all_products = []

    #Constructor
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.all_products.append(self)

    def get_info(self):
        #Prints the product name and the price
        print(f"{self.name}: {self.price / 1000:.3f} OMR")
        
    def total_for(self, quantity):
        #Returns the total price of the product with VAT
        total = quantity * self.price
        vat = total * self.vat_percent / 100
        return int(total + vat)
