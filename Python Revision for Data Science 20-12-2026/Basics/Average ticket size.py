bills = [840, 1260, 990, 1580, 720, 1110, 1340]

total = len(bills)
print(total)
sum_ = 0

for i in bills:
    sum_ = sum_ + i
average = sum_ / total
print(f"The average bill is: {average:.2f}")

