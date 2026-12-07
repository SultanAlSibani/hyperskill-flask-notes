# write your code here!
import requests

currency_cache_store = []
source_currency = input("Enter source currency: ").lower()
site = f"http://www.floatrates.com/daily/{source_currency}.json"
request = requests.get(site).json()

USA = "usd " + request['usd']['rate']
EUR = "eur " + request['eur']['rate']
currency_cache_store.append(USA.split()) 
currency_cache_store.append(EUR.split()) 

in_loop = True
while in_loop == True:
    final_amount = 0
    target_currency = input("Enter target currency: ").lower()
    if target_currency == "":
            break
    amount = input("Enter amount: ")
    if amount == "":
            break
    amount = float(amount)

    print(currency_cache_store)
    print("Checking the cache...")
    in_cache = False
    for cached_currency in currency_cache_store:
        print(cached_currency)
        if target_currency == cached_currency:
              in_cache = True
              print(f"{amount * currency_cache_store[target_currency]}")
        else:
              new_rate = float(request[target_currency]['rate'])
              print(f"{amount * new_rate }")
              currency_cache_store[target_currency] = new_rate
              