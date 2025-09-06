def getbmi(weight,height):
    if weight==0 or height==0:
        print("invalid input")
    else:
        bmi = weight / (height ** 2)
        print(bmi)
        if bmi >=60:
            print("obese")
        elif bmi >=40 and bmi<60:
            print("overweight")
        elif bmi>18 and bmi <40:
            print("normal")
        else:
            print("under weight")

w = float(input("enter your weight")) 
h = float(input("enter your height"))

getbmi(w,h)