monthly_income = float(input("Enter your monthly income: "))

if monthly_income < 25000:
    offer = "Not eligible"
elif monthly_income < 50000:
    offer = "Silver card"
elif monthly_income < 100000:
    offer = "Gold card"
elif monthly_income < 200000:
    offer = "Platinum card"
else:
    offer = "Privilege card"

print(f"Offer: {offer}")
