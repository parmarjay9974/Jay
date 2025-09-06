# hollow square with single asterisk in center
size = 7

for i in range(size):
    for j in range(size):

        if i == 0 or i == size - 1 or j == 0 or j == size - 1:
            print("*",end=" ")
        elif i == size // 2 and j == size // 2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()