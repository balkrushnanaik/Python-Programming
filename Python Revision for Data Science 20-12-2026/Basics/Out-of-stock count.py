stock = [12, 0, 45, 0, 8, 3, 0, 19]
count = 0

for i in stock:
    if i == 0:
        count = count + 1
print(f"{count} : SKUs are out of stock")

