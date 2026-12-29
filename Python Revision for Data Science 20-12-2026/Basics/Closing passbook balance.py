opening = 15000
entries = [2500, -800, 1200, -4500, 300, -150]

for i in entries:
    if i < 0:
        opening = opening + i
print(opening)