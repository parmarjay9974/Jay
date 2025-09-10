import random as rd
print(f"your otp is",rd.randint(1000,9999))
import string
def password(length=9):
    latter = string.ascii_lowercase + string.ascii_uppercase + string.digits
    size = len(latter)-1
    count = 0
    password = []
    while count<length:
        password.append(latter[rd.randint(0,size)])
        count = count+1
    return ''.join(password)
print(password(9))