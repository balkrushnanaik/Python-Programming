n = int(input("Enter the number of cart items: "))
cart_items = []
for i in range(n):
    item = str.lower(input(f"Enter cart item {i + 1}: "))
    cart_items.append(item)

print(f"The cart items are: {cart_items}")
cancelled_item = str.lower(input("Enter the cancelled cart item: "))
cart_items.remove(cancelled_item)
print(f"The updated cart items are: {cart_items}")