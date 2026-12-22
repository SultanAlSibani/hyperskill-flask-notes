from exercises.exercises_003.exercise_03.shop.config import CURRENCY
class Order:
    #Class attributes
    next_id = 1001
    all_orders = []

    #Constructor
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
        #Setting default status of a new order to "pending"
        self.status = "pending"
        self.order_id = Order.next_id
        #Incrementing the order id of the next order by 1
        Order.next_id += 1
        #Adding the new order to a list
        Order.all_orders.append(self)

    def total(self):
        #Returns the total price of the order
        return self.product.total_for(self.quantity)
    #Changing the "status" of the order to "paid"
    def mark_paid(self):
        self.status = "paid"
    #Returns a dictionary of the order
    def to_dict(self):
        return {"order_id":self.order_id, "product": self.product.name, "quantity": self.quantity, "total": self.total(), "status": self.status}
    #Returns details of the order in a string
    def get_info(self):
        return f"#{self.order_id} {self.product.name} x{self.quantity}: {self.total()} {CURRENCY} ({self.status})"
    #Returns the order id and price of the order in a string
    def get_more_info(self):
        return f"Order #{self.order_id} created: {self.total()} {CURRENCY}"