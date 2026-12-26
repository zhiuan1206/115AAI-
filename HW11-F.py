class Score:
    chin_weight = 0
    eng_weight = 0
    math_weight = 0

    def __init__(self, name, chin, eng, math):
        self.name = name
        self.chin = chin
        self.eng = eng
        self.math = math

    @classmethod
    def setWeight(cls, chin, eng, math):
        cls.chin_weight = chin
        cls.eng_weight = eng
        cls.math_weight = math

    def getFinalScore(self):
        total_weight = self.chin_weight + self.eng_weight + self.math_weight
        total = (
            self.chin * self.chin_weight
            + self.eng * self.eng_weight
            + self.math * self.math_weight
        )
        return total / total_weight


N = int(input())
students = {}

for i in range(N):
    command = input().split()

    if command[0] == "weight":
        Score.setWeight(
            int(command[1]),
            int(command[2]),
            int(command[3])
        )

    elif command[0] == "add":
        name = command[1]
        chin = int(command[2])
        eng = int(command[3])
        math = int(command[4])

        if name in students:
            students[name] = Score(name, chin, eng, math)
            print(f"{name} updated")
        else:
            students[name] = Score(name, chin, eng, math)
            print(f"{name} added")

    elif command[0] == "query":
        name = command[1]

        if name in students:
            student = students[name]
            print(
                f"{name}: {student.chin}, {student.eng}, "
                f"{student.math}, {student.getFinalScore():.2f}"
            )
        else:
            print(f"{name}: None")