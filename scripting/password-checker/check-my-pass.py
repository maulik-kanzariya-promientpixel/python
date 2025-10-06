import sys
import hashlib
import requests

if(len(sys.argv)<2):
    print("enter password to test")
    print("ex :  python3 check-my-pass.py <password> ...")
    quit()

_,*passwords = sys.argv

def get_hack_count(hashed_password):
    head = hashed_password[:5]
    tail = hashed_password[5:]
    url = f"https://api.pwnedpasswords.com/range/{head}"
    responce = requests.get(url)

    if(responce.status_code != 200):
        print("Error fetching api, please try again later")
        return 0
    
    password_lines = responce.text.split("\n")
    for password_count in password_lines:
        pwd_hash,count = password_count.split(":") 
        if(pwd_hash == tail):
            return count
    return 0

if(__name__ != "__main__"):
    quit()

for password in passwords:
    hashed = hashlib.sha1(password.encode('utf-8')).hexdigest()
    num_of_hacks = get_hack_count(hashed.upper())
    if num_of_hacks:
        print(f"{password} is not safe")
        print("it was hacked "+str(num_of_hacks)+" times")
    else:
        print(str(password)+"is valid one")

    