class Product:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price

    def get_total(self):
        return self.quantity * self.price

N = int(input())

products = []
total = 0

for i in range(N):
    name, quantity, price = input().split()
    product = Product(name, int(quantity), int(price))
    products.append(product)
    total += product.get_total()

for product in products:
    print(f"{product.name}, #{product.quantity}, NT${product.price}")

print(f"Total: NT${total}")