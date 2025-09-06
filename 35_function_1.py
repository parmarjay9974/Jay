def square(x,y):
    s = x*x +2*x*y +y*y
    return s
x = int(input(" enter the value of x "))
y = int(input(" enter the value of y "))

s = square(x,y)
print(f"value of x = {x}, y = {y}, (x+y)**2 = {s}")