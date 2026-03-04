"""
File Name: Lab8_TylerCollins-2.py
Author: Tyler D. Collins
Date: 3/3/2026

Purpose: This program creates a menu-driven interface that can be used to 
calculate the area and circumference/perimeter of circles and/or rectangles 
based on their user-defined dimensions. The user is first given options to 
choose from of calculations to perform. Based on their selection, the user 
is then prompted to enter values for the dimensions needed to perform the 
chosen calculation. Functions from imported modules will then perform the 
requested calculation, and the result will be output to the terminal. The user 
may then choose to perform another calculation or exit the program.
"""

# Loop to prompt user to request a calculation type, enter corresponding 
# values, and output the results of the calculation. The loop then re-iterates 
# where the user can exit the loop or request another calculation.
is_user_finished: bool = False
while not is_user_finished:

    # Present user with calculation options and ask for their choice
    print("\nGeometry Calculator")
    print("-------------------")
    print("1. Calculate Circle Area")
    print("2. Calculate Circle Circumference")
    print("3. Calculate Rectangle Area")
    print("4. Calculate Rectangle Perimeter")
    print("5. Exit Program\n")
    calculation_choice = int(input("Enter your choice (1-5): "))

    # Guard Clause 1: Exit Condition
    if calculation_choice == 5:
        is_user_finished = True
        continue

# End of program message
print("\nProgram Stopped. Goodbye!\n")