def getMax(*numbers):
    max = numbers[0]
    for num in numbers:
        if max<num:
            max = num 
    return max
max = getMax(99,74,53,20,94,1000,9999)
print(max)