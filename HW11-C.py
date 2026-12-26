n, k = map(int, input().split())

students = list(range(1, n + 1))
result = []
index = 0

while students:
    index = (index + k - 1) % len(students)
    result.append(students.pop(index))

print(*result)