from exercises.exercises_003.exercise_03.shop.product import total_for
class Order:
    next_id = 1001
    all_orders = []

    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
        self.status = "pending"
        order_id = self.next_id
        self.next_id += 1

    def total(self):
        total_for()
    def mark_paid(self):
        self.status = "paid"
    def to_dict(self):
        pass