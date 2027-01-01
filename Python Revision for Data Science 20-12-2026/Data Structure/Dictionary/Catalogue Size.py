# n = int(input("Enter any number: "))
# final_pro = {}
#
# for i in range(n):
#     product = str.lower(input("Enter the product name: "))
#     price = float(input("Enter the price: "))
#     final_pro[product]= price
#
# count = 0
#
# for i in final_pro:
#     count = count + 1
#
#  print(count)
#
n = int(input("Enter any number: "))
final_pro = {} #If the key exists → Update its value.

for i in range(n):
    product = str.lower(input("Enter the product name: "))
    price = float(input("Enter the price: "))
    final_pro[product] = price

count = 0

for i in final_pro:
    count = count + 1

print(count)