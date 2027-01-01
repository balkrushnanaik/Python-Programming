invoice_number = input("enter invoice number: ")
invoice_date = input("enter invoice date: ")
amount = float(input("enter amount: "))

invoice = (invoice_number, invoice_date, amount)

print(invoice[0])
print(f"{invoice[2]:.2f}")
