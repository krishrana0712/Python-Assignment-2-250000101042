# Assignment 2, Question 34: Write a program to calculate the factorial of a given number using a loop.

n = int(input("Enter n: "))
f = 1
for i in range(1, n + 1):
    f *= i
print("Factorial:", f)
