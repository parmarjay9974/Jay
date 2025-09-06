def getmerit(math,science,english,computer,history,drawing):
    print(f"after function maths={math},science={science},english={english},computer={computer},history={history},drawing={drawing}")
    total = math + science + english
    return total

maths = 90 
science = 80
english = 85
computer = 95
history = 70
drawing = 85

x = (getmerit(computer=computer,history=history,drawing=drawing,math=maths,science=science,english=english))
print(f"maths = {maths}, s = {science},e = {english},c = {computer}, h = {history},d= {drawing} rank = {x}")
