deposits = [5000, 12500, 800, 25000, 7300, 14900, 2100]
largest = deposits[0]

for i in deposits:
    for j in deposits:
        if i > j and i > largest:
            largest = i
print(largest)
    

