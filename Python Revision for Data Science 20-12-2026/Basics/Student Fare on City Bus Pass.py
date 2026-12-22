is_student = input("Enter you are student or not : ").lower()

if is_student == "yes":
    print("Student fare")
elif is_student == "no":
    print("Regular fare")
else:
    print("Invalid Input")
