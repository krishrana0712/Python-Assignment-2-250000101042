# Assignment 2, Question 37: Write a program to count the number of digits in a given integer.

n = abs(int(input("Enter integer: ")))
count = 1 if n == 0 else 0
while n > 0:
    count += 1
    n //= 10
print("Digits:", count)
