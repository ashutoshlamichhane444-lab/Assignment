# Task 4:
# The system stores:
# stored_username = "ram"
# stored_password = "python123"
# The user enters a username and password.
# Write a program to check:
# a) Whether both username and password are correct.
# b) Whether the username is incorrect.
# c) Whether the password is incorrect.


stored_username = "ram"
stored_password = "python123"

username = input("Enter username: ")
password = input("Enter password: ")

both_correct = (username == stored_username) and (password == stored_password)
username_incorrect = username != stored_username
password_incorrect = password != stored_password

print("Both username and password correct:", both_correct)
print("Username is incorrect:", username_incorrect)
print("Password is incorrect:", password_incorrect)