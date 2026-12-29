distances = [3.2, 11.5, 8.0, 14.7, 6.4, 19.0, 2.5, 10.0]
count_out = 0
count_in = 0
for i in distances:
    if i > 10:
        count_out = count_out + 1
    else:
        count_in = count_in + 1
print(count_out)
print(count_in)


