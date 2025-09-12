number = int(input("Enter a number: ")) 
while number > 0:
    reminder=number%2
    number=number//2    
    print(reminder,end=' ')