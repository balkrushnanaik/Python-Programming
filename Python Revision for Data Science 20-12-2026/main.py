list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"The list is: {list}")
reverse_list = sorted(list, reverse=True)
print(f"The reversed list is: {reverse_list}")

for i, value in enumerate(list):
    print(f"Index: {i}, Value: {value}")