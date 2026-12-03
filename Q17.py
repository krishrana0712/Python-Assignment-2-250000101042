# Assignment 2, Question 17: Write a program to check whether a number is even or odd using a bitwise operator.

n = int(input("Enter integer: "))
print("Even" if (n & 1) == 0 else "Odd")
