monthly_sales = float(input('Enter your monthly sales: '))

if monthly_sales < 100000:
    commission = monthly_sales * 2 / 100
    print(f'Commission: {commission}')
elif monthly_sales >= 100000 and monthly_sales <= 249999.99:
    commission = monthly_sales * 4 / 100
    print(f'Commission: {commission}')
elif monthly_sales >= 250000 and monthly_sales <= 499999.99:
    commission = monthly_sales * 6 / 100
    print(f'Commission: {commission}')
else:
    commission = monthly_sales * 8 / 100
    print(f'Commission: {commission}')
