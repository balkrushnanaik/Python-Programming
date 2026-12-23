distance = float(input("Enter the delivery distance in kilometers: "))

if distance < 0:
    print("Invalid distance")
elif distance <= 5:
    print("Promise: Same day delivery")
elif distance <= 20:
    print("Promise: Next day delivery")
elif distance <= 100:
    print("Promise: 2-day delivery")
else:
    print("Promise: Standard 5-day delivery")
