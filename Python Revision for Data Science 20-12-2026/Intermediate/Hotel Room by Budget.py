budget = float(input("Enter your budget here: "))

if budget < 2000:
    print("Recommended: Standard Room")
elif budget >= 2000 and budget <=4999.99:
    print("Recommended: Deluxe Room")
elif budget >= 5000 and budget <= 9999.99:
    print("Recommended: Suite")
else:
    print("Recommended: Presidential suite")