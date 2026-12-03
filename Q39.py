# Assignment 2, Question 39: Write a program to check whether a number is prime using a loop.

n = int(input("Enter integer: "))
prime = n > 1 and all(n % i != 0 for i in range(2, int(n ** 0.5) + 1))
print("Prime" if prime else "Not prime")
