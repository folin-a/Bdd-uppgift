class Item:
    def __init__(self, name, amount, price):
        self.name = name
        self.amount = amount
        self.price = price

class Cart:
    max_items = 100

    def __init__(self):
        self.contents = list()
        self.discount = 0
    
    def add_item(self, name, amount, price):
        #Det går inte att lägga till negativt antal i varukorgen
        if amount < 0:
            raise ValueError("Ogiltigt antal")
        total = self.total_items()
        if total + amount > self.max_items:
            amount = self.max_items - total
        if amount <= 0:
            return 0
        #Försöker att hitta en existerande bok i "contents"listan
        for item in self.contents:
            if item.name == name:
                item.amount += amount
                return amount
        #Om ingen existerande bok hittas - lägg till en i varukorgen
        self.contents.append(Item(name, amount, price))
        return amount

    def remove_item(self, name, amount):
        #Om antal är mindre än 0, ge fel
        if amount < 0:
            raise ValueError("Ogiltigt antal")
        #Söker efter bok i varukorgen
        for index, item in enumerate(self.contents):
            #Om boken hittas
            if item.name == name:
                #Om antalet böcker är samma som antal som finns i varukorgen ta bort alla
                if item.amount <= amount:
                    self.contents.pop(index)
                #Annars redusera listan med antalet
                else:
                    item.amount -= amount
                return

    def total_sum(self):
        #Räknar ut totalsumma för varukorgen inklusive eventuell rabatt
        return int(sum(item.price * item.amount for item in self.contents) * (1 - self.discount))

    def total_items(self):
        #Lägger till antalet böcker i listan
        return sum(item.amount for item in self.contents)

    def get_item(self, name):
        #Returnerar både antalet och priset per bok om bok finns i listan
        for item in self.contents:
            if item.name == name:
                return (item.amount, item.price)

    def set_discount(self, discount):
        self.discount = discount

    #Tömning av listan
    def clear(self):
        self.contents.clear()
