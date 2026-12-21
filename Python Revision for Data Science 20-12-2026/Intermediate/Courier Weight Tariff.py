weight = int(input("Enter the weight of your courier: "))

if weight < 1:
    print("Invalid")
elif weight == 1:
    result = 70
    print(f"Charge: {result}")
elif weight == 2:
    result = 110
    print(f"Charge: {result}")
elif weight >=3 and weight <=5:
    result = 180
    print(f"Charge: {result}")
else:
    result = 180 + (weight - 5) * 40
    print(f"Charge: {result}")


