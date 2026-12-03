# Assignment 2, Question 30: Write a program to calculate electricity charges using different slabs with nested if statements.

u = float(input("Enter units: "))
if u <= 100:
    bill = u * 1.5
else:
    if u <= 200:
        bill = 150 + (u - 100) * 2.5
    else:
        bill = 400 + (u - 200) * 4.0
print("Bill:", bill)
