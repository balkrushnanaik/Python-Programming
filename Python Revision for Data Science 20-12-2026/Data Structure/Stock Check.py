n = int(input("Enter the number of products: "))
list_items = []

for i in range(n):
    products = str.lower(input("Enter the SKU names: ").strip())
    list_items.append(products)
print(list_items)

n1 = int(input("Enter the number of products: "))
new_items = []

for i in range(n):
    products_ = str.lower(input("Enter the SKU names: ").strip())
    new_items.append(products_)
print(new_items)

if new_items == list_items:
    print("In Stock")
else:
    print("Out of Stock")
