#!/usr/bin/env python3\
# Created By:Kamche
# Created on: December 1, 2026
# his program asks the user for values
# to use a function
def calculate_area(height, base):
    # Calculate area

    # Calculate the area of the triangle of the user input
    area = 0.5 * base * height

    # display the results
    print("The area is {0} cm².".format(area))


def main():
    # This function gets the base and height

    # this asks the user's input
    height = int(input("Enter the height of the triangle (cm): "))
    base = int(input("Enter the base of the triangle (cm): "))
    print("")

    # Call function
    calculate_area(height, base)


if __name__ == "__main__":
    main()
