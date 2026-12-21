gb = float(input("Enter the data: "))

if gb <= 1:
    print("Plan: Basic 199")
elif gb > 1 and gb < 2:
    print("Plan: Value 299")
elif gb >= 2 and gb < 5:
    print("Plan: Popular 399")
else:
    print("Plan: Unlimited 599")