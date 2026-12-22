payment_mode = input("Enter your payment mode: ").lower()

if payment_mode == "upi":
    print("Cashback applied")
elif payment_mode == "card" and payment_mode == "netbanking":
    print("No cashback")
else:
    print("Invalid Input")
