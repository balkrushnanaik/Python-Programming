units = int(input("Enter your number of units: ")) ## 250
total = 150
if units<=100 and units!=0:
  total+=units*8
  print("Total Units ---> ", units)
  print("Total Bilss ----> ", total)
elif units>100 and units<=300:
  total =total + 100*8+(units-100)*10
  print("Total Units ---> ", units)
  print("Total Bilss ----> ", total)
elif units>300 and units<=500:
  total = total+ 100*8+200*10+(units-300)*12
  print("Total Units ---> ", units)
  print("Total Bilss ----> ", total)
elif units>500:
  total = total +100*8+200*10+200*12+(units - 500)*15
  print("Total Units ---> ", units)
  print("Total Bilss ----> ", total)
else:
  print("Total bill is 150")