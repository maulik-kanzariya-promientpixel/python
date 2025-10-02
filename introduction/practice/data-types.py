# int
a = 5
b = 5
print(a+b)

# float
b = 1.2
print(a+b)

# password length checker in string
user_name = input("enter your name : ")
password = input("enter your password: ")

print(f"Hey!, {user_name} your password {password[0]+"*"*(len(password)-2)+password[-1]} is {len(password)} digits long")


#cannot sort with string
list = [1,23,4,True,2.5]

list.sort()

print(list)
