# write your code here!
import requests

currency_cache = {}
source_currency = input("Enter source currency: ").lower()

site = f"http://www.floatrates.com/daily/{source_currency}.json"
request = requests.get(site).json()
USD = float(request['usd']['rate'])
currency_cache["usd"] = USD
EUR = float(request['eur']['rate'])
currency_cache['eur'] = EUR

while True:
    final_amount = 0
    target_currency = input("Enter target currency: ").lower()
    if target_currency == "":
            break
    amount = input("Enter amount: ")
    if amount == "":
            break
    amount = float(amount)

    print(currency_cache[target_currency])
    print("Checking the cache...")
    in_cache = False
    for cached_currency in currency_cache:
        if target_currency == cached_currency:
              in_cache = True
              print(f"{amount * currency_cache[target_currency]}")
              break
        else:
              pass