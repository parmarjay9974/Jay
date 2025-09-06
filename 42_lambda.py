toDollar = lambda rupees : rupees/86
getInterest = lambda amount,rate,year : (amount*rate*year) / 100
getMax = lambda num1,num2 : num1>num2
isCityExist = lambda  bhavnagar , rajkot , bombay , baroda : int(input(" bhavnagar*rajkot*bombay*barod ")) //1
print(isCityExist())
print(toDollar(10000))
print(getInterest(100000,20,1))
print(getMax(10,50))