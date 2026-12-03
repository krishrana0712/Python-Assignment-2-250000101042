# Assignment 2, Question 25: Write a program to check whether a given year is a leap year.

y = int(input("Enter year: "))
print("Leap year" if (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0) else "Not a leap year")
