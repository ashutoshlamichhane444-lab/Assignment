# Task 2:
# A student receives the following marks:
# a) Python = 75
# b) Mathematics = 65
# c) Database = 80
# d) Networking = 45
# Write a program to:
# 1. Calculate total marks.
# 2. Calculate the average.
# 3. Check whether the average is greater than or equal to 40.
# 4. Check whether the student scored more than 70 in Python.
# 5. Check whether the student scored below 50 in Networking.

Python = 75
Mathematics = 65
Database = 80
Networking = 45
num=4
total=Python + Mathematics + Database + Networking
average=total/4
print(total)
print(average)
print(average>=40)
print(Python>70)
print(Networking < 50)