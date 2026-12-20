from order import Order

from exercises.exercises_003.exercise_03.shop.catalog import dates, honey, frankincense

order_01 = Order(dates, 3)
order_02 = Order(honey, 2)
order_02.mark_paid()
order_03 = Order(frankincense, 1)

for order in Order.all_orders:
    print(order.get_info())