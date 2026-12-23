days = int(input("Enter the number of days for leave request: "))
if days < 1:
    print("Invalid leave request")
elif days == 1:
    print("Leave category: Casual leave")
elif days >= 2 and days <= 3:
    print("Leave category: Short leave")
elif days >= 4 and days <= 7:
    print("Leave category: Privilege leave")
else:
    print("Leave category:  Long leave — manager approval required")


