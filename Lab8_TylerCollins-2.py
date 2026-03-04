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

# Import functions defined in other files/modules. Since two separate functions 
# from different modules use the same local function name (area), aliases are 
# necessary to distinguish between the two functions so corresponding function 
# calls can be made in the correct places
from circle import area as circle_area
from circle import circumference
from rectangle import area as rectangle_area
from rectangle import perimeter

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
    
    # Input Validation for Calculation Choice
    while True:
        try:
            calculation_choice = int(input("Enter your choice (1-5): "))
            while calculation_choice < 1 or calculation_choice > 5:
                print("ERROR: Input must be an integer 1-5 corresponding to "
                "one of the options above.\n")
                calculation_choice = int(input("Enter your choice (1-5): "))
            break
        except ValueError:
            print("ERROR: Input must be an integer 1-5 corresponding to one of "
            "the options above.\n")

    # Guard Clause 1: Exit Condition
    if calculation_choice == 5:
        is_user_finished = True
        continue
   
    # Circle Calculations
    elif calculation_choice == 1 or calculation_choice == 2:
        # Radius Input Validation
        while True:
            try:
                radius_input = float(input("\nEnter the radius of the circle: "))
                while radius_input <= 0:
                    print("ERROR: Radius must be a positive, non-zero number.")
                    radius_input = float(input("\nEnter the radius of the circle: "))
                break
            except ValueError:
                print("ERROR: Cannot accept text as input. Radius must be a " 
                "positive, non-zero number.")
        # Circle Area
        if calculation_choice == 1:
            print(f"\nThe area of the circle is {circle_area(radius_input):.2f}")
        # Circle Circumference
        else:
            print(f"\nThe circumference of the circle is {circumference(radius_input):.2f}")
    
    # Rectangle Calculations
    elif calculation_choice == 3 or calculation_choice == 4:
        # Width Input Validation
        while True:
            try:
                width_input = float(input("\nEnter the width of the rectangle: "))
                while width_input <= 0:
                    print("ERROR: Width must be a positive, non-zero number.")
                    width_input = float(input("\nEnter the width of the rectangle: "))
                break
            except ValueError:
                print("ERROR: Cannot accept text as input. Width must be a " 
                "positive, non-zero number.")
        # Height Input Validation
        while True:
            try:
                height_input = float(input("\nEnter the height of the rectangle: "))
                while height_input <= 0:
                    print("ERROR: Height must be a positive, non-zero number.")
                    height_input = float(input("\nEnter the height of the rectangle: "))
                break
            except ValueError:
                print("ERROR: Cannot accept text as input. Height must be a " 
                "positive, non-zero number.")
        # Rectangle Area
        if calculation_choice == 3:
            print("\nThe area of the rectangle is "
                  f"{rectangle_area(width_input, height_input):.2f}")
        # Rectangle Perimeter
        else:
            print(f"\nThe perimeter of the rectangle is "
                  f"{perimeter(width_input, height_input):.2f}")

    # Pause program so user can view the calculation result
    pause_input = input("\nPress Enter to continue...")
    
# End of program message
print("\nProgram Stopped. Goodbye!\n")