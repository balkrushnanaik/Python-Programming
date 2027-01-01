n = int(input("Enter any number: "))
n2 = int(input("Enter the product name that you want to remove: "))
final = {}

for i in range(n):
    product = str.lower(input("Enter your product name. ").strip())
    sku = int(input("Enter the SKU Code: "))
    final[product] = sku

