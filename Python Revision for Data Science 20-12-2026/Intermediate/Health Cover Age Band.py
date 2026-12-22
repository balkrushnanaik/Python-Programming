
age = int(input("Enter your age: "))

if age < 18:
    print("Not eligible")
elif age <= 35:
    print("Young adult — base premium")
elif age <= 50:
    print("Middle age — standard premium")
elif age <= 65:
    print("Senior — elevated premium")
else:
    print("Super senior — special underwriting")
