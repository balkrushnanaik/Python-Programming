hours = int(input("Enter the number of hours parked: "))

if hours < 0:
    print("Invalid hours")
elif hours == 0:
    print("Parking: 0.00")
elif hours == 1:
    print("Parking: 30.00")
elif hours <= 3:
    print("Parking: 50.00")
elif hours <= 6:
    print("Parking: 80.00")
else:
    charge = 80 + (hours - 6) * 20
    print(f"Parking: {charge:.2f}")
