products = ["Atta 62", "Milk 58", "Sugar 45"]
d = {}

for i in products:
    name, price = i.split()
    d[name] = int(price)

print(d)