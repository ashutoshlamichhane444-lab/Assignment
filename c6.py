# Your application has these registered usernames:
# registered_users = ["ram", "sita", "hari", "gita"]
# Write a program that accepts a new username and checks:
# a) Whether the username is already registered.
# b) Whether it is available.



username=input("Make one username for yourself using num and alphabet")
registered_users = ["ram", "sita", "hari", "gita"]
if username in registered_users:
    print("this username already exists")
else:
    print("uername available")
    