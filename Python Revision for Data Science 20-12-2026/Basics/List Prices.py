n = int(input("Enter any number: "))
final_prod = []
final = {}

for i in range(n):
    product = str.lower(input("Enter the product name: "))
    price = float(input("Enter the product price: "))
    final[product] = price

for i in final.values():
    final_prod.append(i)
print(final_prod)