sku_code = input("Enter your sku code: ").upper()

if "PER" in sku_code:
    print("Perishable — use cold storage")
else:
    print("Non-perishable")