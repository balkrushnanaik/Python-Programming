pin_flag = input("Enter your pin flag: ").lower()
balance = float(input("Enter your bank balance: "))
daily_limit = float(input("Enter your today\'s remaining limit: "))
amount = float(input("Enter amount to withdraw: "))



if pin_flag == "yes":
    if amount > 0:
        if amount <= daily_limit:
            if amount % 100 == 0:
                if amount <= 10000:
                    if amount <= balance:
                        balance = balance - amount
                        print(f"Transaction successful | New balance: {balance:.2f}")
                    else:
                        print("Transaction declined: insufficient balance")
                else:
                    print("Transaction declined: exceeds daily limit")
            else:
                print("Transaction declined: exceeds per-transaction limit")
        else:
            print("Transaction declined: amount must be a multiple of 100")
    else:
        print("Transaction declined: invalid amount")
else:
    print("Transaction declined: invalid PIN")



