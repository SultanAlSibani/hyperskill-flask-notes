items = {"Dates": 1500, "Honey":2800, "Frankincense": 4500}

def find_price(name):
    is_found = False
    for item in items:
        if item == name:
            is_found = True
            output = items[item]
    if is_found == False:
        output = 0
    return output
if __name__ == "__main__":
    print(find_price("Honey"))