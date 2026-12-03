# Assignment 2, Question 36: Write a program to reverse a given integer using a while loop.

n = abs(int(input("Enter integer: ")))
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print("Reversed:", rev)
