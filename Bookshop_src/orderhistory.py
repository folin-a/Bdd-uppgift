from cart import Item

class PaymentInfo:
    amount = 0
    payment_type = "card"
    #etc

class Order:
    def __init__(self, items, time, payment_info):
        self.items = items
        self.time = time
        self.payment_info = payment_info
    
    def total_sum(self):
        return sum(item.price * item.amount for item in self.items)

    def total_items(self):
        return sum(item.amount for item in self.items)


class OrderHistory:
    def __init__(self):
        self.history = list()

    def add_order(self, items, time, payment_info):
        self.history.append(Order(items, time, payment_info))
        self.history.sort(reverse = True, key = lambda item: item.time)

    def get_history(self):
        return self.history

class OrderHistoryPage:
    items_per_page = 20

    def __init__(self, history):
        self.history = history.get_history()
        self.pages = int((len(self.history) - 1) / self.items_per_page + 1)

    def get_page(self, page_nr):
        if len(self.history) == 0:
            return "Du har inga tidigare beställningar"
        return self.history[page_nr * self.items_per_page:(page_nr + 1) * self.items_per_page]
