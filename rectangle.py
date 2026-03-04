"""
File Name: rectangle.py
Author: Tyler D. Collins
Date: 3/3/2026

Purpose: The purpose of this program is to calculate and return the area (via 
the area(width, height) function) and/or perimeter (via the 
perimeter(width, height) function) of a rectangle with user-defined width and
height dimensions.
"""

# Task-Based Function for rectangle area
def area(width: float, height: float):
    """Calculates the area of a rectangle of given width and height

    Args:
        width (float): Measurement (length) of how wide a rectangle is
        height (float): Measurement (length) of how tall a rectangle is

    Returns:
        The total area (float) of a rectangle of given width and height
    """
    return width * height

# Task-Based Function for rectangle perimeter
def perimeter(width: float, height: float):
    """Calculates the perimeter of a rectangle of given width and height

    Args:
        width (float): Measurement (length) of how wide a rectangle is
        height (float): Measurement (length) of how tall a rectangle is

    Returns:
        The total perimeter (float) of a rectangle of given width and height
    """
    return (2*width) + (2*height)