n_west = int(input("Enter the number of west zones: "))

west_zones = ()

for i in range(n_west):
    zone = str.lower(input(f"Enter zone {i + 1}: "))
    west_zones += (zone,)
print("West Zones:", west_zones)

n_east = int(input("Enter the number of east zones: "))
east_zones = ()
for i in range(n_east):
    zone = str.lower(input(f"Enter zone {i + 1}: "))
    east_zones += (zone,)
print("East Zones:", east_zones)

all_zones = west_zones + east_zones
print("All Zones:", all_zones)
