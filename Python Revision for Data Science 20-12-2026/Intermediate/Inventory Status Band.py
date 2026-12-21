units = int(input("Enter stock quantity: "))

if units == 0:
    print("Stock Status: Out of Quantity")
elif units >= 1 and units <= 10:
    print("Stock Status: Critical")
elif units >= 11 and units <= 50:
    print("Stock Status: Low")
elif units >= 51 and units < 200:
    print("Stock Status: Adequate")
elif units >= 200:
    print("Stock Status: Excess")
else:
    print("Invalid Stock")

