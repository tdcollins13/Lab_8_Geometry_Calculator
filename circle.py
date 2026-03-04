"""
File Name: circle.py
Author: Tyler D. Collins
Date: 3/3/2026

Purpose: The purpose of this program is to calculate and return the area (via 
the area(radius) function) and/or circumference (via the circumference(radius) 
function) of a circle based on a radius specified by the user.
"""

# Task-Based Function for circle area
def area(radius: float):
    """Calculates the area of a circle with the given radius

    Args:
        radius (float): The radius of the circle of interest

    Returns:
        The total area (float) of a circle with the given radius
    """
    return (radius * radius * 3.14)

# Task-Based Function for circumference
def circumference(radius: float):
    """Calculates the circumference of a circle with the given radius

    Args:
        radius (float): The radius of the circle of interest

    Returns:
        The circumference (float) of a circle with the given radius
    """
    return (2 * 3.14 * radius)