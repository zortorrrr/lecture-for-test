# Name: Kasithat Panya
# Student ID: 6810545450

import math

while True:
    try:
        num = input("Enter a non-negative number: ")
        nums = float(num)
    except ValueError:
        print("Error: Invalid input. Please enter a number.")
        continue

    if nums < 0:
        print("Error: Cannot calculate the square root of a negative number.")
        continue

    print(f"The square root of {float(nums)} is {math.sqrt(nums)}.")

    break
