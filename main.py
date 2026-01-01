sonlar = []

n = int(input("Nechta son kiritasiz? "))

for i in range(n):
    son = int(input(f"{i+1}-son: "))
    sonlar.append(son)

print("Eng katta:", max(sonlar))
print("Eng kichik:", min(sonlar))
print("O‘rtacha:", sum(sonlar) / len(sonlar))
