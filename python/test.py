# write your code here!
import requests

currency_cache_store = []
source_currency = input("Enter source currency: ").lower()
site = f"http://www.floatrates.com/daily/{source_currency}.json"
request = requests.get(site).json()

def check_rate():
        counter = 0
        while True:
                target_currency = input("Enter target currency: ").lower()
                if target_currency == "":
                        break
                amount = input("Enter amount: ")
                if amount == "":
                        break
                amount = float(amount)

                print("Checking the cache...")
                in_cache = False
                counter = 0
                while counter < len(currency_cache_store):
                        if currency_cache_store[counter][0] == target_currency:
                                print("Oh! It is in the cache!")
                                print(f"You received {round(amount * float(currency_cache_store[counter][1]), 2)} {target_currency.upper()}.")
                                in_cache = True
                                break
                        else:
                                counter = counter + 1
                                continue
                if in_cache == False:
                        print("Sorry, but it is not in the cache!")
                        new_rate = float(request[target_currency]['rate'])
                        print(f"You received {round((amount * new_rate),2)} {target_currency.upper()}.")
                        new_entry = f"{target_currency} {new_rate}"
                        currency_cache_store.append(new_entry.split())

if source_currency == 'usd':
       EUR = "eur " + request['eur']['rate']
       currency_cache_store.append(EUR.split())
       check_rate()
elif source_currency == 'eur':
        USA = "usd " + request['usd']['rate']
        currency_cache_store.append(USA.split())
        check_rate()
else:
        USA = "usd " + request['usd']['rate']
        EUR = "eur " + request['eur']['rate']
        currency_cache_store.append(USA.split()) 
        currency_cache_store.append(EUR.split())
        check_rate()

