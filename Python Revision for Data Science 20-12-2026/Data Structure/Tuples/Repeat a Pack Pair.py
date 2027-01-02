product_name = str.lower(input("Enter the product name: "))
unit_name = str.lower(input("Enter the unit name: "))
n = int(input("Enter the number of packs: "))

product_pack = (product_name, unit_name) * n
print("Product Pack:", product_pack)