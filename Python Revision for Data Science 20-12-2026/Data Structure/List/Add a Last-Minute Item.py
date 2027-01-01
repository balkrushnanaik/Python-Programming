n = int(input("Enter the number products: "))
list_ = []

for i in range(2):
    products = str.lower(input("Enter the product name: "))
    list_.append(products)
print(list_)
new_product = str.lower(input("Enter the new product name: "))
list_.append(new_product)
print(list_)