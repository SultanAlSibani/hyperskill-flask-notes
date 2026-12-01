def print_module(number):
    print(f"{number}. This is an imported module.")
def some_module(number):
    print(f"{number}. This is some module.")
first_name = "Faris"
last_name = "Juma"

#Prevents imported module from accessing this part
if __name__ == "__main__":
    print("This is from a custom module")