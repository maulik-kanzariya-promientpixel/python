while(True):
    first_num = int(input("Enter first value "))
    operator = input("Enter Operator ")
    second_num = int(input("Enter second value "))
    if(operator == "+"):
        print(first_num+second_num)
    elif (operator == "-"):
        print(first_num - second_num)
    elif (operator == "*"):
        print(first_num * second_num)
    elif (operator == "/"):
        print(first_num / second_num)
    else:
        print("invalid operator")
    choice = input("do you want to contine (y/n) ")
    if(choice == "n"):
        break
    elif (choice == "y"):
        continue
    else:
        print("invalid choice continued")
