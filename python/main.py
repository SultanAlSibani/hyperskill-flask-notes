#Imports a module
import modules.custom_modules as custom_modules
from modules.custom_modules import print_module
#Imports math module
import math 
from random import choice
#Imports string module
import string
#Imports a package
import numpy as np
from shop.orders.create import create_order
#Starts using requests
import requests
#Import JSON
import json
from modules.books import books_dict
#Imports class
from Book import Book
from pathlib import Path

#------------------ Syntax ------------------
print("------------------ Syntax ------------------\n")
#Prints code on console
print("1. Hello world!")
#Prints string with quotes
print("2. I'm doing well Alhamdulilah")
print('3. His name is "Omar Salim"')
#Prints in multi-line
print("""4.
   The
   boy
   goes
   to
   the
   shop""")
#String interpolation
print(f"5. The boy bought {2} apples")
print(f"6. The weather was {23.456:.1f} degrees")
print()

#------------------ Data types ------------------
print("------------------ Data types ------------------\n")
#Strings
print("1. This is a String")
#int
print("2.",-2)
#float
print("3.",10.6)
#bool
did_pass = True
has_knowledge = False
print("4.", did_pass)
#Prints type of data
print("5.",type("Hello"))
print("6.",type(4))
print("7.",type(5.2))
print("8.",type(has_knowledge))
#Creates a dictionary
men_in_sports = {"Football": 10, "Basketball": 5, "Swimming": 6}
print(f"9. {men_in_sports}")
empty_dict = {}
print(f"10. {empty_dict}")
mishkak_prices = dict({"Chicken": 250}, Meat=250, Squid=300, Salmon = "later")
print(f"11. {mishkak_prices}")
#Creates nested dictionaries
games_dict = {"PC": {"Project Wingman": "Flight", "Battlefield 6": "Shooter"},
              "PS5": {"Fifa 27": "Sports", "Forza Horizon 5": "Cars"}}
print(f"12. {games_dict}")
print(f"13. {games_dict['PC']['Battlefield 6']}")
#Adding dictionaires
test_dict = {}
test_dict["Name"] = "Saif"
test_dict["Age"] = 29
test_dict["Occupation"] = "Student"
print(f"14. {test_dict}")
test_dict["Name"] = "Sultan"
print(f"15. {test_dict}")

print()

#------------------ Variables ------------------
print("------------------ Variables ------------------\n")
#Initialising a variable
boat = "SpeedyBee"
print("1.", boat)
boat = "Slowy"
print("2.", boat)
#Initialises multiple variables
test_first_name, test_last_name = "Ali", "Khan"
print("3.", test_first_name, test_last_name)
#r allows use of characters without escaping
print(r"4. \ ")
#Takes input
test_input = input("Enter a name: ")
print("5. Greetings,", test_input)
#Converts string input to int
print("Enter an int:")
test_int_input = int(input())
print("6.", type(test_int_input))
#Converts string input to float
print("Enter a float:")
test_float_input = float(input())
print("7.", type(test_float_input))
#Operations
print("8.", 4 + 2)
print("9.", 0 - 2)
print("10.", 23 / 5)
print("11.", 23 // 4)
var_001 = 5
print("12.", var_001 * 3)
#Modulo
print("13.", 32 % 7)
#Power
print("14.", 3 ** 3)
#ٌRepeating string
print("15.", "Repeat this " * 3)
print()

#------------------ Comparisons ------------------
print("------------------ Comparisons ------------------\n")
var_004 = 5
var_005 = -10
var_006 = 4

#Greater than
print("1.", var_004 > var_005)
#Less than
print("2.", var_004 < var_006)
#Equal to
print("3.", var_004 == var_005)
#Not equal to
print("4.", var_004 != var_005)
#Greater than or equal to
print("5.", var_006 >= var_005)
#Less than or equal to
print("6.", var_004 <= var_005)
#OR
print("7.", var_004 <= var_005 or var_006 > var_005)
#AND
print("8.", var_005 <= var_006 and var_006 == var_004)
print()

#------------------ Conditions ------------------
print("------------------ Conditions ------------------\n")
#if statement
if 5 < 10:
   print("1. Five is less than 10")
print("   Not all numbers are equal.")

#if-else statement
animals_001 = ["cat", "lion", "dog", "rabbit", "turtle"]
animals_with_k9 = ["cat", "lion", "dog"]
animal_002 = "lion"

if animal_002 in animals_001:
   print("2. Your animal is in the zoo.")
   if animal_002 in animals_with_k9:
      print("   Aaaaand it's a k9!")
else:
   print("2. Your animal is not in the zoo.")
#elif statement
age_001 = 34
if age_001 >= 60:
   print("3. Senior")
elif age_001 >= 18:
   print("3. Adult")
else:
   print("3. Under-age")
print()

#------------------ Loops ------------------
print("------------------ Loops ------------------\n")
#While loop
var_008 = 0
print("1.")
while var_008 < 4:
   print("     ",var_008)
   var_008 += 1
#For loop - string
word_001 = "World"
print("2.")
for character in word_001:
   print("     ",character)
#For loop - list
fruits_001 = ["Apples", "Mangoes", "Grapes", "Bananas", "Oranges"]
print("3.")
for fruit in fruits_001:
   print(f"    {fruit}")
#For loop - range
print("4.")
for x in range(10):
   print(x+2)
print("5.")
start = 5
end = 60
increment = 10
for i in range(start, end, increment):
   print(f"    {i}")
#Nested for loop
print("6.")
first_names_001 = ["Omar", "Bilal"]
last_names_001 = ["Al-Zakwani", "Al-Fawzan"]
for first_name in first_names_001:
   for last_name in last_names_001:
      print(f"    {first_name} {last_name}")
#Breaks the loop
animals_002 = ["Cat", "Dolphin","Bird", "Wolf"]
print("7.")
for animal_003 in animals_002:
   print("     ", animal_003)
   if animal_003 == "Bird":
      break
#Continues the iteration
print("8.")
for animal_004 in animals_002:
   if animal_004 == "Dolphin":
      continue
   print("     ",animal_004)
#Pass - does nothing
#while True:
   #pass
print()

#------------------ Functions ------------------
print("------------------ Functions ------------------\n")
#Finds length of string
print("1.", len("Wisdom"))
#Finds the sum of given numbers
print("2.", sum((17, 3)))
#Finds max or min numbers
print("3.", min(10, 3, 6, 2))
print("4.", max(10, 3, 6, 2))
#Rounds a number
var_002 = 12.5434
print("5.", round(var_002, 3))
#Converting to int
print("6.", int(var_002))
#Converting to float
print("7.", float(var_002))
#Absolute values
print("8.", abs(-723))
#power
print(f"9. {pow(4, 2)}")
#Removes trailing and leading spaces
var_007 = input("10. Enter a string: ").strip()
print(var_007)
#Creates a funcion
def hello():
   print("11. Hello world!")
hello()
#Creates a funcion with parameters
def multiply(x, y):
   return x * y
var_009 = multiply(5, 3)
print(f"12. {var_009}")
#Creates an empty function
def function_001():
   pass
#Runs an imported module
print_module(13)
custom_modules.some_module(14)
print(f"15. {custom_modules.first_name} {custom_modules.last_name}")
#Chooses randomly
apples_001 = ["Red", "Pink Lady", "Green"]
print(f"16. {choice(apples_001)}")
#Upper cases all characters in a string
test_string_001 = "The man was great"
print(f"17. {test_string_001}")
print(f"18. {test_string_001.upper()}")
#Lower cases all characters in a string
print(f"19. {test_string_001.lower()}")
#Capitalises the first letters of every segment in a string
var_010 = "THe boy ate a saNdwich"
print(f"20. {string.capwords(var_010)}")
#Captilises only the first letter of a string
var_011 = var_010.capitalize()
print(f"21. {var_011}")
#Replaces strings
var_011 = var_011.replace("sandwich", "pizza")
print(f"22. {var_011}")
#Starts with
long_string = "Abdullah"
print(f"23. {long_string.startswith("A")}")
print(f"24. {long_string.startswith("B")}")
#Ends with
print(f"25. {long_string.endswith("a")}")
print(f"26. {long_string.endswith("h")}")
#factorial
print(f"27. {math.factorial(6)}")
#log
print(f"28. {math.log(10)}")
#pi
print(f"29. {math.pi}")
#e
print(f"30. {math.e}")
#floor
print(f"31. {math.floor(4.903)}")
#ceil
print(f"32. {math.ceil(2.354)}")
#square root
print(f"33. {math.sqrt(100)}")
#Accesses a function from a package
create_order(34, 15)
print()

#------------------ Lists ------------------
print("------------------ Lists ------------------\n")
#Creates a list
list_of_numbers = [2, 43, 3, 7, 10]
print("1.", list_of_numbers)
list_of_letters = ["a", "x", "k", "p"]
print("2.", list_of_letters)
list_of_mix = ["g", 2, "apple", 31]
print("3.", list_of_mix)
#Creates a list of characters from a string
list_from_string = list("Test")
print("4.", list_from_string)
#Splits a string into a list
words_001 = "The boy ate a burger"
print(f"5. {words_001.split()}")
words_002 = "Cat-dog-bat-crow"
print(f"6. {words_002.split("-")}")
#Joins strings into a list
list_of_words = ["Table", "Chair", "Screwdriver", "Wrench", "Hammer"]
print(f"7. {"-".join(list_of_words)}")
#Splits lines in a string into a list
long_text = 'first line\nsecond line\nthird line\nfourth line'
list_001 = long_text.splitlines()
print(f"8. {list_001}")
#Finds the length of a list
list_002 = [4, 3, "kite", 6, "car"]
print("9.", len(list_002))
#Adds a value to the end of a list
print("10. Before:", list_002)
list_002.append(29)
print("   After :", list_002)
#Removes first occurrence of a value
list_003 = [7, 34, 11, 83, 34, 2]
print("11. Before:", list_003)
list_003.remove(34)
print("   After :", list_003)
#Accesses item in list
print("12.", list_003[1])
#Accesses characters in a string
var_003 = "Hello!"
print("13.", var_003[4])
#Changing elements in a list
list_004 = ["Apple", "Milk", "Orange", "Coffee"]
print("14. \n   Before:", list_004)
list_004[2] = "Bread"
print("   After:", list_004)
#Changing character in a string wont work
animal_001 = "Cat" #animal[1] = "o" doesn't work and throws a TypeError
#Accesses elements from the end
print("15.", list_003[-3])
print()

#------------------ HTTP ------------------
print("------------------ HTTP ------------------\n")
#Retrieves informations from a server
request_001 = requests.get("https://hyperskill.org/learn/step/6752")
print(f"1. {request_001}")
#Accesses response code
print(f"2. {request_001.status_code}")
if request_001:
   print(f"3. Success")
else:
   print(f"3. Fail")
#Reads content of server response
request_001.text
#Finds the exact encoding
print(f"4. {request_001.encoding}")
#Reads the header
request_001.headers
#Accesses headers
print(f"5. {request_001.headers['content-type']}")
print()

#------------------ JSON ------------------
print("------------------ JSON ------------------\n")
#Converts python dictionary to a JSON file
with open(rf"{Path(__file__).parent}/books.json","w") as json_file:
   json.dump(books_dict, json_file)
#Converts python dictionary to a JSON string
json_str = json.dumps(books_dict, indent=2)
print(f"1. {type(json_str)}")
#Converts JSON data to python object
with open(rf"{Path(__file__).parent}/books.json", "r") as json_file:
    books_dict_from_json = json.load(json_file)
print(f"2. {type (books_dict_from_json)}")
print(f"3. {books_dict_from_json == books_dict}")
#Converts a JSON string to a python object
python_str = json.loads(json_str)
print(f"4. {type(python_str)}")

#------------------ Class ------------------
print("------------------ Class ------------------\n")
#Creates new instance of class Book
my_book = Book("Place_holder", 10)
#Prints class attributes
print(f"1. {my_book.cover}")
print(f"2. {my_book.material}")
print(f"3. {my_book.all_books}")

muslim = Book("Sahih Muslim", 4000)
bukhari = Book("Sahih Bukhari", 4700)
print("4.")
for book in Book.all_books:
   #Prints class attributes
   print(f"Material: {book.material}")
   #Prints instance variables
   print(f"{book.name} - Pages: {book.pages}")
#Calling a method
print("5.")
bukhari.get_info()

#------------------ Exception handling ------------------
print("------------------ Exception handling ------------------\n")
var_012 = 4
var_013 = 3
#Tries the block of code
try:
   result_001 = var_012 / 0
   result_002 = var_013 / 5
#Specifies the exception that needs to be handled
except ZeroDivisionError:
   print("You cannot divide by zero!")
except TypeError:
   print("Invalid type")
#If there are no exceptions caught run this block
else:
   print(f"Your result = {result_001}")
#Finally must run
finally:
   print("1. This must be printed")

try:
   result_001 = var_012 / var_013
   result_002 = var_013 / 5
#To catch all possible exceptions
except Exception:
   print("There has been an error.")
else:
   print(f"2. Your result = {result_001}")