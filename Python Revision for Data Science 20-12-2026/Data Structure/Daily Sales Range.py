try:
    n = int(input("Enter the number of sales records: "))
    list_sales = []

    for i in range(n):
        sales = int(input(f"Enter sales record {i + 1}: "))
        list_sales.append(sales)

    print(f"The sales records are: {list_sales}")
    print(f"The maximum sales record is: {max(list_sales)}")
    print(f"The minimum sales record is: {min(list_sales)}")

except Exception as e:
    print(f"An error occurred: {e}")