status = input("Enter your KYC status: ").lower()

if status == "verified":
    print("Account can be activated")
elif status == "pending" or status == "rejected":
    print("Complete KYC to proceed")
else:
    print("Invalid input")
