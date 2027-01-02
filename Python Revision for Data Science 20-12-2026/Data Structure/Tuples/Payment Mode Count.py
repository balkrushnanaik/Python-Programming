n = int(input("Enter the number of payments: "))
payment_modes = ()
for i in range(n):
    mode = str.lower(input(f"Enter payment mode {i + 1}: "))
    payment_modes += (mode,)
print("Payment Modes:", payment_modes)

count = 0
checked_modes = str.lower(input("Enter the payment mode to count: "))
for mode in payment_modes:
    if mode == checked_modes:
        count += 1
print("Count of", checked_modes, "payment mode:", count)