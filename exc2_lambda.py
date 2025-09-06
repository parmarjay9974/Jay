isCityExist = lambda City_1,city_2 : (City_1*city_2)
City_1 = ['bombay','baroda','rajkot','ahemdabad']
city_2 = ['bombay','baroda','rajkot','ahemdabad','bhavnagar']

result = City_1 is city_2
print(f"{result}")

result = City_1 is not city_2
print(f"{result}")