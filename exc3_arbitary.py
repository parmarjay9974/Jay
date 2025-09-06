def getsecond(hours,minites,second):
    total_second = hours*3600+minites*60+second
    return total_second
print(getsecond(5,43,21))