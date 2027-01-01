n = int(input("Enter any number: "))
final = {}
final_f = {}

for i in range(n):
    product = str.lower(input("Enter the product name: "))
    price = float(input("Enter the product price: "))
    final[product] = price

n2 = int(input("Enter updated number: "))
for j in range(n2):
    product = str.lower(input("Enter the product name: "))
    price = float(input("Enter the product price: "))
    final_f[product] = price

final_f.update(final)
print(final_f)