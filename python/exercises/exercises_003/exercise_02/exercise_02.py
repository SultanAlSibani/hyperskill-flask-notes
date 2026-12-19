#imports package
from exercises.exercises_002.exercise_03.shop.orders import validate
#Keeps score of number of attempts
attempts = 0
#Runs a loop
while True:
    #Try block
    try:
        #Increase number of attepmts by 1 for each loop
        attempts += 1
        #Asks user for a number
        quantity = int(input("Quantity: "))
    #Throws an error a non number value is enter
    except ValueError:
        print("Not a number")
    else:
        """
        Checks if number is between 1 and 50 inclusively:
        - Breaks when true
        - Otherwise prints a message and continues to loop
        """
        if validate.is_valid_quantity(quantity) == True:
            break
        else:
            print("Quantity must be between 1 and 50")

print(f"Accepted {quantity} after {attempts} attempts")