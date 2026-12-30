n = int(input("Enter your number: "))
final = {}
for i in range(n):
  usr_inp = str.lower(input("Enter customer name and date with space: "))# Priya 2026-04-12

  lst = usr_inp.split(" ")
  final[lst[0]] = lst[1]

print(final)