# Assignment 2, Question 38: Write a program to calculate the sum of digits of a given number.

n = abs(int(input("Enter integer: ")))
s = 0
while n > 0:
    s += n % 10
    n //= 10
print("Sum of digits:", s)
