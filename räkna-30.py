resultat = []

for number in range(30, 0, -1):
    if number % 5 == 0:
        resultat.append(number)
print(f"Resultat: {resultat}", end="")
