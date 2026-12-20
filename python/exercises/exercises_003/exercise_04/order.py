class Order:
    next_id = 1001
    all_orders = []

    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
        self.status = "pending"
        self.order_id = Order.next_id
        Order.next_id += 1
        self.all_orders.append(self)

    def total(self):
        return self.product.total_for(self.quantity)
    def mark_paid(self):
        self.status = "paid"
    def to_dict(self):
        pass
    def get_info(self):
        return f"#{self.order_id} {self.product.name} x{self.quantity}: {self.total()} OMR ({self.status})"