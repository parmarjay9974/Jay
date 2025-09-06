# write a program tp make sum of all digits in given number

number = int(input("enter number"))
sum = 0

while number>0:
     remainder = number % 10
     sum = sum + remainder
     number = number // 10
    
print(sum)