def sharePayment(people, amount):
    total = amount * 110 // 100
    per_person = total // people
    return total, per_person

people, amount = map(int, input().split())

total, per_person = sharePayment(people, amount)

print(f"Total: NT${total}, Per person: NT${per_person}")