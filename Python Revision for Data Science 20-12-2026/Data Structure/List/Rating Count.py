n = int(input("Enter the number of ratings: "))
ratings = []
target_rating = int(input("Enter the target rating: "))
for i in range(n):
    rating = int(input(f"Enter rating {i + 1}: "))
    ratings.append(rating)
print(f"The ratings are: {ratings}")
count = 0
for rating in ratings:
    if rating == target_rating:
        count += 1
print(f"The number of times the target rating appears is: {count}")