bills = [499, 1500, 799, 2499, 999, 3200, 650, 1800]
count = 0

for i in bills:
    if i >= 1000:
        count = count + 1
print(count)