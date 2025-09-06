# write a program to findout factorial of given number


number = int(input("enter number"))
factorial = number
multiplier = number - 1 

while multiplier>=1:
    factorial = factorial * multiplier
    multiplier=multiplier - 1

print(factorial)