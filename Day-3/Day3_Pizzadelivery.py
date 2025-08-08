print("Welcome to Pizza Deliveries!")
size = input("What size pizza do ou want? S, M or L: ")
pepperoni = input("Do you want to add Pepperoni in your Pizza? Y or N: ")
e_chees = input("Do you want extra chees in your pizza? Y or N: ")
if size == "S":
    bill = 15
    if pepperoni == "Y":
        bill +=2
    else:
        bill = 15
elif size == "M":
    bill = 20
    if pepperoni == "Y":
        bill += 3
    else:
        bill = 20
elif size == "L":
    bill = 25
    if pepperoni == "Y":
        bill += 3
    else:
        bill = 25
if e_chees == "Y":
    bill = bill+1
    print(f"your Final Bill of your {size} pizza is $ {bill}")
else:
    print(f"your Final Bill of your {size} pizza is $ {bill}")
    

