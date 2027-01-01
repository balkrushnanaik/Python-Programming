n = int(input("Enter any number: "))
final = {}

for i in range(n):
    product = str.lower(input("Enter your product name. ").strip())
    sku = int(input("Enter the SKU Code: "))
    final[product] = sku
print(final)
