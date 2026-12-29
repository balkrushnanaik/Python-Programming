customer = "sneha patil"
# Method 1
# new_cust = customer.title()
# print(new_cust)

# Method 2
# name = []
#
# for i in customer.split():
#     name.append(i.capitalize())
#
# print(" ".join(name))

name = list(customer.split()) #Split function is used to seperate string in word wise. Otherwise it will seperate element wise
print(name)

new_name = []
for i in name:
    new_name.append(i.capitalize())
print(" ".join(new_name))




