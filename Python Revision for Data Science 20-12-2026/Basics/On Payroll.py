n = int(input("Enter any number: "))
final_dict = {}

for i in range(n):
    product = str.lower(input("Enter your product name: "))
    price = int(input("Enter your product price: "))
    final_dict[product] = int(price)

name = str.lower(input("Check product name: "))

for i, j in final_dict.items():
    if name == i:
        print("On payroll")
        break
else:
    print("Not on payroll")



