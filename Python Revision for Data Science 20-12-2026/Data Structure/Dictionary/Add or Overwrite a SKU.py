n = int(input("Enter any number: "))
final_pro = {}
unique_pro = {}

for i in range(n):
    product = str.lower(input("Enter the product name: "))
    price = float(input("Enter the price: "))
    final_pro[product] = price
print(final_pro)
