def cal(a,b):
    sum = a+b
    sub = a-b
    return sum,sub

a = int(input("enter the value of a"))
b = int(input("enter the value of b"))

r = cal(b=b,a=a)
print(r)

def division(a,b):
    remainder = a%b
    division = a/b 
    return division,remainder

a = int(input("enter the value of a"))
b = int(input("enter the value of b"))

r = division(b,a)
print(r)