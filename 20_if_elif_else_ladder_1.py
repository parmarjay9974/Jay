# write a program for income tax:-
monthly_income = int(input("enter monthly income"))
gross_income = monthly_income * 12
if gross_income>2400001:
    tax = 30
elif gross_income>2000001:
    tax = 25
elif gross_income>1600001:
    tax = 20
elif gross_income>1200001:
     tax = 15
else:
     tax = 0
tax = (gross_income * tax) / 100
net_income = gross_income - tax
print(f"gross income = {gross_income} tax = {tax} net income = {net_income}")    