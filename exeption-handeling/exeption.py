num1=None
operator=None
num2=None

while True:
    try:
        num1=int(input("enter first number"))
        operator = int(input('''
            1)totlal
            2)subtraction
            3)multiplicatin
            4)Division
        '''))
        if(operator > 4 or operator < 0):
            raise ValueError("throw error")
        num2=int(input("enter second number"))
    except ValueError:
        print("please enter valid number")
    else:
        if(operator == 1):
            print(num1+num2)
        elif (operator ==2):
            print(num1-num2)
        elif (operator ==3):
            print(num1*num2)
        elif (operator ==4):
            print(num1/num2)
