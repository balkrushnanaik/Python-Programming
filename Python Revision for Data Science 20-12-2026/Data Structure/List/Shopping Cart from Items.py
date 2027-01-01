n = int(input("Enter the number of products: "))
list_ = []

for i in range(n):
    products = str.upper(input("Enter the product: "))
    list_.append(products)
print(list_)

