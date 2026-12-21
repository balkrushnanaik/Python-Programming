zone = input("Enter the your zone: ").lower()

match zone:
    case "local":
        print(f"Shipping:{40:.2f}")
    case "zonal":
        print(f"Shipping: {80:.2f}")
    case "national":
         print(f"Shipping: {120:.2f}")
    case "international":
        print(f"Shipping: {350:.2f}")
    case _:
        print("Invalid Zone")