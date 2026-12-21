annual_spend = float(input("Enter your annual spend: "))

if annual_spend < 10000:
    print('Loyalty tier: Bronze')
elif annual_spend >= 10000 and annual_spend <= 24999.99:
    print('Loyalty tier: Silver')
elif annual_spend >= 25000 and annual_spend <= 49999.99:
    print('Loyalty tier: Gold')
else:
    print('Loyalty Tier: Platinum')