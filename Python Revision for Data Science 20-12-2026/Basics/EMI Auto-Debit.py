account_balance = float(input("Enter your account balance: "))
emi_amount = float(input("Enter your ami amount: "))

if account_balance >= emi_amount:
    print("EMI auto-debit successful")
else:
    print("EMI auto-debit failed")