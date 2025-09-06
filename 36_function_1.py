def getsquare(n):
    square = n*n
    return square

def setdate():
    print('01-07-2025')

def getpi():
    pi = 3.14159
    return pi

def getdays(dayOfweek):
    if dayOfweek == 1:
        print("monday")
    if dayOfweek == 2:
        print("tuesday")
    if dayOfweek == 3:
        print("wednesday")
    if dayOfweek == 4:
        print("thursday")
    if dayOfweek == 5:
        print("friday")
    if dayOfweek == 6:
        print("saturday")
    if dayOfweek == 7:
        print("sunday")

n= int(input("enter the number"))
x = getsquare(n)
print(x)

setdate()

p = getpi()
print(" value of pi is ",p)

d = int(input("enter the day number"))
getdays(d)