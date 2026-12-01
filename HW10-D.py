class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def calculate_average(self):
        return sum(self.scores) / len(self.scores)

name = input()
N = int(input())

student = Student(name)

for i in range(N):
    command = input().split()

    if command[0] == "add":
        student.add_score(int(command[1]))
    elif command[0] == "avg":
        print(f"{student.calculate_average():.2f}")