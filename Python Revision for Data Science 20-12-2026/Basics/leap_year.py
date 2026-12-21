year = int(input('Enter any year: '))

if year % 100 == 0 and year % 400 == 0:
    print(f'The year {year} is a Leap year')
elif year % 4 == 0 and year % 100 != 0:
    print(f'The year {year} is a Leap year')
else:
    print(f'The year {year} is not leap year')