# Assignment 2, Question 14: Write a program to check whether a number is divisible by both 3 and 5 using logical operators.

n = int(input("Enter integer: "))
print("Divisible by 3 and 5:", n % 3 == 0 and n % 5 == 0)
