# Assignment 2, Question 3: Write a program to calculate the remainder without using the modulus operator.

a = int(input("Enter dividend: "))
b = int(input("Enter divisor: "))
print("Remainder:", a - (a // b) * b)
