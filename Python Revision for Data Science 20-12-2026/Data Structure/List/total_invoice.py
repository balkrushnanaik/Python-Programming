n = int(input("Enter the number of amount records: "))
list_amounts = []

for i in range(n):
    amount = int(input(f"Enter amount record {i + 1}: "))
    list_amounts.append(amount)

print(f"The total invoice amount is: {sum(list_amounts):.2f}")