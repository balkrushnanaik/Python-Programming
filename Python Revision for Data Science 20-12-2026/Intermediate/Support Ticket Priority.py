issue_type = input("Enter the issue type (Outage, Payment, Delivery, General): ").lower()

if issue_type == "outage":
    print("Priority: Critical")
elif issue_type == "payment":
    print("Priority: High")
elif issue_type == "delivery":
    print("Priority: Medium")
elif issue_type == "general":
    print("Priority: Low")
else:
    print("Invalid issue type")
