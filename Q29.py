# Assignment 2, Question 29: Write a program to check whether a number is divisible by 5 and 11.

n = int(input("Enter integer: "))
print("Divisible by 5 and 11" if n % 5 == 0 and n % 11 == 0 else "Not divisible by 5 and 11")
