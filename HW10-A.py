class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)


N = int(input())

for i in range(N):
    W, H = map(int, input().split())
    rect = Rectangle(W, H)

    print(f"Area: {rect.get_area()}, Perimeter: {rect.get_perimeter()}")