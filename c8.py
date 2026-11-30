Item=["Momo","Pizza","Coke"]
tmomo=150*4
tpizza=400*2
tcoke=80*2
total=tcoke+tmomo+tpizza
if total>=1000:
    print(f"The total after 10 percent discount and 13% vat is : ,{ (total - (10/100 *total) ) * 13/100 + (total - (10/100 *total))} ")
else:
    print(f"No discount ,No vat ")