class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, item_name):
        for item in self.items:
            if item.name == item_name:
                self.items.remove(item)
                break

    def get_total(self):
        total = 0
        for item in self.items:
            total += item.price
        return total


N = int(input())
cart = ShoppingCart()

for i in range(N):
    command = input().split()

    if command[0] == "add":
        name = command[1]
        price = int(command[2])
        item = Item(name, price)
        cart.add_item(item)

    elif command[0] == "remove":
        cart.remove_item(command[1])

    elif command[0] == "total":
        print(f"Total: {cart.get_total()}")