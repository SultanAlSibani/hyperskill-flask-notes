
class Order:
    next_id = 1001
    all_orders = []

    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
        self.status = "pending"
        self.order_id = self.next_id
        self.next_id += 1
        self.all_orders.append(self)

    def total(self):
        pass
    def mark_paid(self):
        self.status = "paid"
    def to_dict(self):
        pass
    def get_info(self):
        return f"#{self.order_id} {self.product.name} x{self.quantity}: OMR ({self.status})"