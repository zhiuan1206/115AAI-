class Fighter:
    def __init__(self, name, hp, atk):
        self.name = name
        self.hp = hp
        self.atk = atk

    def attack(self, target):
        target.hp -= self.atk
        print(f"{self.name} attacks {target.name} for {self.atk} damage.")

A_name, A_hp, A_atk = input().split()
B_name, B_hp, B_atk = input().split()

A = Fighter(A_name, int(A_hp), int(A_atk))
B = Fighter(B_name, int(B_hp), int(B_atk))

while A.hp > 0 and B.hp > 0:
    A.attack(B)
    if B.hp <= 0:
        break

    B.attack(A)
    if A.hp <= 0:
        break

if A.hp > 0:
    print(f"{A.name} wins!")
else:
    print(f"{B.name} wins!")