n = int(input("Enter the number of customers: "))
list_customers = []
for i in range(n):
    customer = str.lower(input(f"Enter customer name {i + 1}: "))
    list_customers.append(customer)

print(f"The VIP queue is: {list_customers}")
vip_customer = str.lower(input("Enter the VIP customer name: "))
list_customers.insert(0, vip_customer)
print(f"The updated VIP queue is: {list_customers}")