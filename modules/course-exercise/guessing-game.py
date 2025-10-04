from random import randint
from sys import argv

start = 1
end=10

if(len(argv) < 3):
    print("start and end is not defined")
    print("default taked : 1 ~ 10")
else:
    _,start,end = argv

random_num = randint(int(start),int(end))
max_tries = round(int(end)/2)
tries=0
while True:
    if(tries >= max_tries):
        print(f"you took {tries} to guess but failed")
        quit()
    try:
        user_number = int(input("enter guessed number : "))
        tries+=1
        if(user_number == random_num):
            print(f"congrates you took {tries} to win")
            break
        elif(user_number > random_num):
            print("Go Low")
        elif (random_num > user_number):
            print("Go High")
    except:
        print("invalid input")