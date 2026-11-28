# Exercise 1: Product Catalog Basics (Difficulty 1)

# Scenario: A small shop's backend keeps its product names in an in-memory list. The owner adds one new product and retires another. Each product also has a SKU code string.

# Requirements:

# [ ] Create a list with "Dates", "Coffee", "Honey", "Frankincense".
# [ ] Read a new product name with input() and add it to the end of the list.
# [ ] Remove "Coffee" from the list.
# [ ] Print the list before and after the changes, plus the number of products.
# [ ] Store the SKU "DT-01" in a variable. Print it as a list of characters and print its length.

# Example (input Halwa):

# Before: ['Dates', 'Coffee', 'Honey', 'Frankincense']
# After: ['Dates', 'Honey', 'Frankincense', 'Halwa']
# Products: 4
# SKU characters: ['D', 'T', '-', '0', '1']
# SKU length: 5

# Concepts used: lists, append, remove, len, list() on a string, input,
# print with commas
print("---------------- Excercise 1 ----------------\n")
ex_001_product = input("Enter product name: ")

ex_001_list = ["Dates", "Coffee", "Honey", "Frankincense"]
print("Before:", ex_001_list)

ex_001_list.append(ex_001_product)
ex_001_list.remove("Coffee")
print("After: ", ex_001_list)

print("Products:", len(ex_001_list))

ex_001_sku = "DT-01"
print("SKU characters:", list(ex_001_sku))
print("SKU length:", len(ex_001_sku))
print()

# Exercise 2: Order Line Total (Difficulty 2)

# Scenario: Prices in Oman are often stored as whole baisa (1 OMR = 1000 baisa) to avoid decimal errors. Your function-to-be calculates one order line with 5% VAT.

# Requirements:

# [ ] Read the unit price (int, in baisa) and the quantity (int).
# [ ] Calculate subtotal = price * quantity.
# [ ] Calculate VAT at 5% as a whole number of baisa (round down).
# [ ] Calculate total = subtotal + VAT.
# [ ] Print all three values with labels.

# Example 1: price 1500, quantity 3 → Subtotal: 4500, VAT: 225, Total: 4725
# Example 2: price 999, quantity 1 → Subtotal: 999, VAT: 49, Total: 1048

# Concepts used: int(input()), *, +, //, variables

print("---------------- Excercise 2 ----------------\n")

ex_002_price = int(input("Enter unit price: "))
ex_002_quantity = int(input("Enter quantity: "))

ex_002_subtotal = ex_002_price * ex_002_quantity
ex_002_vat = ex_002_subtotal * 5 // 100
ex_002_total = ex_002_subtotal + ex_002_vat

print("price,", ex_002_price, ", quantity", ex_002_quantity,
      "→ Subtotal:", ex_002_subtotal, ", VAT:", ex_002_vat,
      ", Total:", ex_002_total
      )
print()

# Exercise 3: Daily Sales Summary (Difficulty 3)

# Scenario: An end-of-day job receives four order totals (in baisa) and prints a summary for the shop owner.

# Requirements:

# [ ] Read four order totals with int(input()).
# [ ] Store them in a list and print the order count using len.
# [ ] Print total revenue using sum in the double-parentheses form from your notes.
# [ ] Print the smallest and largest order using min and max.
# [ ] Print the average order value using /, rounded to the nearest whole baisa with round.

# Example (inputs 4725, 1200, 8900, 3050):

# Orders: 4
# Revenue: 17875
# Smallest: 1200
# Largest: 8900
# Average: 4469

# Concepts used: int(input()), lists, len, sum, min, max, /, round

print("---------------- Excercise 3 ----------------\n")

ex_003_input_001 = int(input("Enter order 1: "))
ex_003_input_002 = int(input("Enter order 2: "))
ex_003_input_003 = int(input("Enter order 3: "))
ex_003_input_004 = int(input("Enter order 4: "))
print()

ex_003_list_001 = [ex_003_input_001, ex_003_input_002, ex_003_input_003, ex_003_input_004]

ex_003_order_count = len(ex_003_list_001)
print("Orders:", ex_003_order_count)

ex_003_total_revenue = sum((ex_003_input_001, ex_003_input_002, ex_003_input_003, ex_003_input_004))

print("Revenue:", ex_003_total_revenue)
print("Smallest:", min(ex_003_list_001))
print("Largest:", max(ex_003_list_001))
print("Average:", round(ex_003_total_revenue / ex_003_order_count))
print()

# Exercise 4: Pagination Calculator (Difficulty 4)

# Scenario: Your API returns records in pages. A client asks for page N, and you must work out where that page starts and how many pages exist in total.
# Resembles: a classic phone-screen question about API pagination.

# Requirements:

# [ ] Read total_records, page_size and page_number as ints.
# [ ] Print the offset (how many records to skip before this page starts).
# [ ] Print the number of full pages.
# [ ] Print the leftover records that don't fill a page.
# [ ] Print the total pages needed, counting a partial last page, using only operators from your notes.
# [ ] Both examples below must give the right total.

# Example 1 (47, 10, 3): offset 20, full pages 4, leftover 7, total pages 5
# Example 2 (50, 10, 1): offset 0, full pages 5, leftover 0, total pages 5

# Concepts used: int(input()), //, %, *, -, +, variables

print("---------------- Excercise 4 ----------------\n")

ex_004_total_records = int(input("Enter total records: "))
ex_004_page_size = int(input("Enter maximum page size: "))
ex_004_page_number = int(input("Enter page number: "))

ex_004_offset = (ex_004_page_size * (ex_004_page_number - 1))

ex_004_number_of_full_pages = ex_004_total_records // ex_004_page_size

ex_004_leftover = ex_004_total_records % ex_004_page_size

ex_004_total_pages = (ex_004_total_records + (ex_004_page_size - 1)) // ex_004_page_size

print("offset", ex_004_offset, ", full pages", ex_004_number_of_full_pages, ", leftover", ex_004_leftover, ", total pages", ex_004_total_pages)
print()

# Exercise 5: Order Intake Report, Capstone (Difficulty 5)

# Scenario: Combine the earlier pieces into one script that handles a new order and prints a report. This is the start of a tiny order system.
# Resembles: a take-home "order summary" task.

# Requirements:

# [ ] Print a 3-line banner with a multi-line string, e.g. ====== ORDER INTAKE ====== on the middle line.
# [ ] Reuse Exercise 1: start with the 4-product catalog, add the product from input(), remove "Coffee", and print the catalog and its size.
# [ ] Show the catalog at 3 products per page and print how many pages are needed (reuse Exercise 4's logic with len).
# [ ] Reuse Exercise 2 for two order lines. Read price and quantity for each, using separate variables for each line, then print both line subtotals.
# [ ] Print the combined subtotal using sum, the 5% VAT (rounded down), and the grand total.
# [ ] Print the larger and smaller line subtotal.
# [ ] Print the type() of the raw input() value for the first price, and the type() after converting it.
# [ ] Print the path C:\reports\orders\2026 exactly as shown, using a raw string.

# Example (inputs Halwa, 1500, 3, 800, 2; wording is up to you, the values must match):

# ====== ORDER INTAKE ======
# Catalog: ['Dates', 'Honey', 'Frankincense', 'Halwa'] 4
# Catalog pages: 2
# Line totals: 4500 1600
# Subtotal: 6100
# VAT: 305
# Total: 6405
# Largest line: 4500 Smallest line: 1600
# Raw type: <class 'str'> Converted type: <class 'int'>
# Report path: C:\reports\orders\2026

print("---------------- Excercise 5 ----------------\n")

ex_005_list = ["Dates", "Coffee", "Honey", "Frankincense"]
ex_005_page_size = 3

ex_005_added_product = input("Enter added product name: ")
ex_005_product_a_price_before_conversion = input("Enter line 1 price: ")
ex_005_product_a_price = int(ex_005_product_a_price_before_conversion)
ex_005_product_a_quantity = int(input("Enter line 1 quantity: "))
ex_005_product_b_price = int(input("Enter line 2 price: "))
ex_005_product_b_quantity = int(input("Enter line 2 quantity: "))

ex_005_list.remove("Coffee")
ex_005_list.append(ex_005_added_product)

ex_005_product_a_total = ex_005_product_a_price * ex_005_product_a_quantity
ex_005_product_b_total = ex_005_product_b_price * ex_005_product_b_quantity

ex_005_subtotal = ex_005_product_a_total + ex_005_product_b_total
ex_005_vat = ex_005_subtotal * 5 // 100
ex_005_total = ex_005_subtotal + ex_005_vat
ex_005_largest_line = max(ex_005_product_a_total, ex_005_product_b_total)
ex_005_smallest_line = min(ex_005_product_a_total, ex_005_product_b_total)

ex_005_total_pages = (((len(ex_005_list)) + (ex_005_page_size - 1)) //ex_005_page_size)

print("\n====== ORDER INTAKE ======\n")

print("Catalog:", ex_005_list, len(ex_005_list))
print("Catalog pages:", ex_005_total_pages)
print("Line Totals:", ex_005_product_a_total, ex_005_product_b_total)
print("Subtotal:", ex_005_subtotal)
print("VAT:", ex_005_vat)
print("Total:", ex_005_total)
print("Largest line:", ex_005_largest_line, "Smallest line:", ex_005_smallest_line)
print("Raw type:", type(ex_005_product_a_price_before_conversion), "Converted type:", type(ex_005_product_a_price))
print(r"Report path: C:\reports\orders\2026")

