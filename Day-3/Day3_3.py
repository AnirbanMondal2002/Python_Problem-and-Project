# Nested Condition

print("Welcome! To the Rolercoster Ride")
height = int(input("Please! Enter your height in cm: "))
if height>=120:
    print("Congatulation! You can eligible for ride")
    age = int(input("Enter your age for finding the Best price of ride: "))
    if(age<12):
        t_price = 5
        print("Your Ticket price is $5")
    elif(age>=12 and age<=18):
        t_price = 7
        print("Your Ticket price is $7")
    elif(age>=45 and age<=55):
        t_price = 0
        print("You Can Ride Free of Cose. Thank You")
    else:
        t_price = 12
        print("Your Ticket price is $12")
pic = input("Are you interested to take picture Yes or No. (If yes, then add $3 extra with the ticket price): ")
if(pic == "yes"):
    t_price = t_price + 3
    print(f"Your Final Ticket price: ${t_price}")
    
        
else:
    print("Sorry! You are not eligible to ride")