import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, other_point):
        return math.sqrt((self.x - other_point.x) ** 2 + (self.y - other_point.y) ** 2)

x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

A = Point(x1, y1)
B = Point(x2, y2)

print(f"{A.distance_to(B):.4f}")