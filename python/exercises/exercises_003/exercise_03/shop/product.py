class Product:
    vat_percent = 5
    all_products =[]

    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.all_products.append(self)

    def get_info(self):
        print(f"{self.name}: {self.price / 1000:.3f} OMR")
        
    def total_for(self, quantity):
        total = quantity * self.price
        vat = total * self.vat_percent / 100
        return int(total + vat)
