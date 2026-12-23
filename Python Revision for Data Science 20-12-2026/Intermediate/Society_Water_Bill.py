consumption = float(input("Enter water consumption in cubic meters: "))
fixed_charge = 50

if consumption < 0:
    print("Invalid consumption")
else:
    if consumption <= 10:
        water_charge = consumption * 5
    elif consumption <= 20:
        water_charge = 10 * 5 + (consumption - 10) * 8
    elif consumption <= 30:
        water_charge = 10 * 5 + 10 * 8 + (consumption - 20) * 12
    else:
        water_charge = 10 * 5 + 10 * 8 + 10 * 12 + (consumption - 30) * 18

    bill = fixed_charge + water_charge
    print(f"Bill: {bill:.2f}")
