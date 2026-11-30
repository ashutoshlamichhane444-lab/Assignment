# A customer buys:
# a) 3 packets of noodles at Rs. 25 each
# b) 2 bottles of juice at Rs. 80 each
# c) 1 packet of biscuits at Rs. 120
# Write a program to:
# 1. Calculate the total price of each product.
# 2. Calculate the grand total.
# 3. Check whether the customer has Rs. 500.
# 4. Calculate the remaining money if they can pay.
# 5. Calculate how much money they are short if they cannot pay


total_noodles = 25 * 3
total_juice = 80 * 2
total_biscuits = 120 * 1

total = total_biscuits + total_juice + total_noodles
customer_money = 500

print("Total noodles:", total_noodles)
print("Total juice:", total_juice)
print("Total biscuits:", total_biscuits)
print("Grand total:", total)

if customer_money >= total:
    remaining_money = customer_money - total
    print("Can pay: True")
    print("Remaining money:", remaining_money)
else:
    short_money = total - customer_money
    print("Can pay: False")
    print("Short money:", short_money)

