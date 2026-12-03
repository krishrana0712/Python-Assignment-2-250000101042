# Assignment 2, Question 40: Write a program to print all prime numbers within a given range.

a = int(input("Start: "))
b = int(input("End: "))
for n in range(max(2, a), b + 1):
    if all(n % i != 0 for i in range(2, int(n ** 0.5) + 1)):
        print(n, end=" ")
print()
