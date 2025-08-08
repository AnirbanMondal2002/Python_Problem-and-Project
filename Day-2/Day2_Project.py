# Tip Calculator Project

print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12, or 15? "))
split = int(input("How many peoplr to split the bill? "))
cal = (bill + tip)/split
f_bill = round(cal,2)
print("Each Person shold pay:" + str(f_bill))