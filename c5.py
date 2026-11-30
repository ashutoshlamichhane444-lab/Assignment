# Task 5:
# A shopping application offers:
# a) 10% discount if the bill is Rs. 5,000 or more.
# b) Free delivery if the bill is Rs. 2,000 or more.
# c) An additional membership benefit if the customer is a member.
# Write a program to check:
# 1. Whether the customer qualifies for the discount.
# 2. Whether free delivery is available.
# 3. Whether the customer is a member.
# 4. Whether the customer qualifies for at least one benefit.

shopping=int(input("whats your total price"))
membership=True
if shopping >=5000:
    print("10 percent dis available")
elif shopping>=2000:
    print("Free delivery Available")
elif membership:
    print("Additional bonus")
else:
    print("Not eligible for any bonus ,Thanks")






