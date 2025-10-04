import os 
from translation import translate
script_dir = os.path.dirname(os.path.abspath(__file__))

while True:
    choice=1
    try:
        choice = int(input("what do you wanted to do (1:read,2:write)"))
    except:
        print("invalid input default taked Read")
    if(choice == 1):
        print('''
            1 . English (default)
            2.  Hindi
            3.  Gujrati
            4.  Chinese   
        ''')
        try:
            lang = int(input("enter laungague in what you wanted to read : "))
        except:
            print("invalid lang default taked English")
        try:
            with open(script_dir+"/file.txt",mode="r") as my_file:
                terminal_size = os.get_terminal_size()
                print("*"*terminal_size.columns)
                print(translate(lang,my_file.read()))
                print("*"*terminal_size.columns)
        except:
            print("unable to read file please try again")
    else:
        print("--- > write quit: to exit write mode")
        while True:
            line = input(":(write): ")
            try:
                with open(script_dir+"/file.txt",mode="a") as my_file:
                    if(line == "quit:"):
                        break
                    my_file.write("\n"+line)
            except:
                print("unable to write file please try again later")