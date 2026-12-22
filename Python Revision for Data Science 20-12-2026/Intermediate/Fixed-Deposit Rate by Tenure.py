tenure = int(input("Enter your tenure in Months: "))

if tenure < 3:
    print("Minimum tenure is 3 months")
elif tenure >= 3 and tenure <= 6:
    print("Interest rate: 5.50%")
elif tenure >= 7 and tenure <= 12:
    print("Interest rate: 6.50%")
elif tenure >= 13 and tenure <= 24:
    print("Interest rate: 7.00%")
elif tenure >= 25 and tenure <= 60:
    print("Interest rate: 7.25%")
elif tenure > 60:
    print("Interest rate: 6.75%")