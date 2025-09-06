num1 = float(input("enter first number"))
num2 = float(input("enter second number"))
num3 = float(input("enter third number"))

if num1 > num2:
    if num1 > num3:
        print(f"{num1} is largest number")
    else:
         print(f"{num3} is largest number")
else:
    if num2 > num3:
       print(f"{num2} is largest number")
    else:
        print(f"{num3}is largest number")
print("good bye.....!")