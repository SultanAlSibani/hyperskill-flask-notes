line_of_data = 'DT-01,Dates,3\nHN-02,Honey,2\nFK-03,Frankincense,1'
#Splits data string into a list of data
list_of_data = line_of_data.splitlines()
#Initiating a list
list_of_items = []
#Printing the length of a list
print(f"{len(list_of_data)} lines")

#Looping over a list to extract and print data about products
for data in list_of_data:
    items = data.split(",")
    list_of_items.append(items[1])
    print(f"{items[1]} x{items[2]} (SKU {items[0]})")
    if items[0].startswith('FK'):
        print("  ^ premium item")

#Joins the items of a list into a sigle string
print(f"{' / '.join(list_of_items)}")
#Manipulating a string
note = "pls deliver after maghrib"
note = note.replace("pls", "please")
note = note.capitalize()
print(f"Note: {note}")
#Printing with decimals
print(f"Dates price: {1500 / 1000:.3f} OMR")