is_magician = input("are you a magician (y/n): ")
is_expert = input("are you an expert at this (y/n): ")

is_magician = True if is_magician == "y" else False
is_expert = True if is_magician == "y" else False

if is_magician and is_expert:
    print("your master magician")
elif is_magician and not(is_expert):
    print("your getting there keep pushing")
else:
    print("you need magic")