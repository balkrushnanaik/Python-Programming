n = int(input("Enter the number of cities served: "))
served_cities = ()
for i in range(n):
    city = str.lower(input(f"Enter city {i + 1}: "))
    served_cities += (city,)    
print("Served Cities:", served_cities)

search_city = str.lower(input("Enter the city to check if it is served: "))
if search_city in served_cities:
    print(f"The city '{search_city}' is served.")
else:
    print(f"The city '{search_city}' is not served.")