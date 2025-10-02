numbers = []
while(True):
    condition = input("do you want to add num (1/0) ")
    if(condition == "0"):
        break
    else:
        num = input("enter value to add to list ")
        numbers.append(num)

for number in numbers:
    print("wow thats huge number" if int(number)>50 else "thats small num")
