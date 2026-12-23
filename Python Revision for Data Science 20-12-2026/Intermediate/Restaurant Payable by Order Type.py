food_total = float(input("Enter the total food amount: "))
order_type = input("Enter the order type (Dine-in, Takeaway, Delivery): ").capitalize()

if order_type == "Dine In":
    service_charge = food_total * 5 / 100
    payable = food_total + service_charge
    print(f"Payable: {payable:.2f}")
elif order_type == "Takeaway":
    print(f"Payable: {food_total:.2f}")
elif order_type == "Delivery":
    payable = food_total + 40
    print(f"Payable: {payable:.2f}")
else:
    print("Invalid order type")
