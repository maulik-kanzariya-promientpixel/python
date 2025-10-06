from hikerapi import Client
import json

ACCESS_KEY = "85bnjjs36m9pmh4hyo7hhayttw7f8uia"
cl = Client(token=ACCESS_KEY)

username = input("Enter Instagram username: ").strip()

try:
    user_data = cl.user_by_username_v2(username)
    print(json.dumps(user_data, indent=4))
except Exception as e:
    print("Error fetching user:", e)
