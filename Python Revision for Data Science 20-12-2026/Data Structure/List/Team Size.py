n = int(input("Enter the number of employees: "))
employee_name = []
for i in range(n):
    name = str.lower(input(f"Enter the name of employee {i + 1}: "))
    employee_name.append(name)
print(employee_name)
count = 0
for i in employee_name:
    count += 1
print(f"The total number of employees are: {count}")