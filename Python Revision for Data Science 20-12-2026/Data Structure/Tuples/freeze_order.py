n = int(input("Enter the number of products: "))
products = ()
for i in range(n):
    product_name = str.lower(input(f"Enter product name {i + 1}: "))
    products += (product_name,)
print("Products:", products)