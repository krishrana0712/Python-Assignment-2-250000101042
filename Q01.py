# Assignment 2, Question 1: Write a program to perform addition, subtraction, multiplication and division on two numbers.

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Add:", a + b, "Sub:", a - b, "Mul:", a * b, "Div:", a / b if b != 0 else "Undefined")
