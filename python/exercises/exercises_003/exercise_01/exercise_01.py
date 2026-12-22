order_text = 'DT-01,Dates,3\nHN-02,Honey,2\nFK-03,Frankincense,1'
#Splits data string into a list of data
lines = order_text.splitlines()
#Initiating a list
list_of_items = []
#Printing the length of a list
print(f"{len(lines)} lines")

#Looping over a list to extract and print line about products
for line in lines:
    parts = line.split(",")
    sku = parts[0]
    product_name = parts[1]
    quantity = parts[2]
    list_of_items.append(product_name)

    print(f"{product_name} x{quantity} (SKU {sku})")
    if sku.startswith('FK'):
        print("  ^ premium item")

#Joins the items of a list into a single string
print(f"Items: {' / '.join(list_of_items)}")
#Manipulating a string
note = "pls deliver after maghrib"
note = note.lower()
note = note.replace("pls", "please")
note = note.capitalize()
print(f"Note: {note}")
#Printing with decimals
print(f"Dates price: {1500 / 1000:.3f} OMR")