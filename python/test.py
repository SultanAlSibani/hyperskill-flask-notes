import requests
import json

user_currency = input("Enter currency: ")
site = f"http://www.floatrates.com/daily/{user_currency}.json"
request = requests.get(f"{site}").json()
if request:
   print(f"Success")
else:
   print(f"Fail")
#print(request)
print(f"{request["usd"]}")
print(f"{request["eur"]}")