M, N = map(int, input().split())

products = {}

for i in range(M):
    name, price = input().split()
    products[name] = int(price)

for i in range(N):
    name = input()
    print(products[name])