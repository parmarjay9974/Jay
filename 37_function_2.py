def nsquare(x=0,y=0):
    seq = x*x + 2*x*y* + y**2
    return seq

x = int(input(" enter the value of x "))
y = int(input(" enter the value of y "))

print("both arg is given",nsquare(x,y))
print("x=2",nsquare(x=2))
print("y=3",nsquare(y=3))
