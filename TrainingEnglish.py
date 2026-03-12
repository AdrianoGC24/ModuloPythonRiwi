
# Multiplication Table Generator
# This program prompts the user to enter a number and a range,
# then displays the multiplication table for that number.

try:
    # Display header message
    print("==============================")
    print("=====Multiplication Table=====")
    print("==============================")

    # Get the number to multiply from the user
    number = int(input("Enter the number to multiply: "))
    
    # Get the range limit for the multiplication table
    table_limit = int(input("Enter the number up to which you want the multiplication table: "))

    # Loop from 1 to the specified limit and display multiplication results
    for i in range(1, table_limit + 1):
        print(f"{number} x {i} = {number * i}")
        
# Handle ValueError exception if user enters non-numeric values
except ValueError:
    print("You can only enter numbers")