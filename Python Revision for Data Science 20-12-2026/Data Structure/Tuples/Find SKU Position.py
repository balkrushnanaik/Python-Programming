n = int(input("Enter the number of SKUs: "))
skus = ()
for i in range(n):
    sku = str.lower(input(f"Enter SKU {i + 1}: "))
    skus += (sku,)
print("SKUs:", skus)

search_sku = str.lower(input("Enter the SKU to find its position: "))
if search_sku in skus:
    position = skus.index(search_sku) + 1
    print(f"The position of SKU '{search_sku}' is: {position}")
else:
    print(f"SKU '{search_sku}' not found.")