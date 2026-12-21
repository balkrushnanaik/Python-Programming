age = int(input("Enter your age: "))
salary = float(input("Enter your salary: "))
score = float(input("Enter your credit score: "))
emi = float(input("Enter your existing emi: "))

if age >= 21 and age <= 58:
    if salary >= 25000:
        if score >= 700:
            if emi <= salary * 0.40:
                print("Approved")
            else:
                print("Rejected: EMI")
        else:
            print("Rejected: Income")
    else:
        print("Rejected: Credit Score")
else:
    print("Rejected: Age")