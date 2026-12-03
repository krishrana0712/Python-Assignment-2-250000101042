# Assignment 2, Question 10: Write a program to calculate the sum of the digits of a two-digit number.

n = int(input("Enter two-digit number: "))
print("Sum of digits:", (abs(n) // 10) + (abs(n) % 10))
