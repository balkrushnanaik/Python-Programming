try:
    ## shopkeeper
    n = int(input("Enter number of categories: "))

    final = {}
    for i in range(n):
        product = str.lower(input("Enter your product name: "))
        price = float(input("Enter your product price: "))
        final[product] = price

    ## user end

    name = str.lower(input("Enter your product name: "))

    for i, j in final.items():
        if name in final.keys():
            if name == i:
                print(f"Price for {i} -----> Rs. {j}")
        else:
            print("Stock Not available...")
            break

    print(final[name])
    # print(final)
except Exception as e:
    print(f"Error is: {e}")