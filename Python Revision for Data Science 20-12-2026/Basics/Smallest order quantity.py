quantities = [4, 12, 1, 8, 3, 15, 2, 9]
smallest = quantities[0]

for i in quantities:
    for j in quantities:
        if i < j and i < smallest:
            smallest = i
print(smallest)
