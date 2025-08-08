import random
human = int(input("Enter your choice 0 for Rock, 1 for papper, 2 for scessior: "))
if human == 0:
    print("You Choice: Rock")
elif human == 1:
    print("You Choice: Papper")
elif human == 2:
    print("You Choice: Scessior")
else:
    print("Enter right choice...")

computer = (["Rock", "Papper", "Scessior"])
c_choice = random.choice(computer)
print("Computer Choose: " +c_choice)

if human == 0 and c_choice == "Scessior":
    print("Human Won the Game")
elif human == 1 and c_choice == "Rock":
    print("Human Won the Game")
elif human == 2 and c_choice == "Papper":
    print("Human Won the Game")
    
elif human == 2 and c_choice == "Rock":
    print("Computer Won the Game")
elif human == 0 and c_choice == "Papper":
    print("Computer Won the Game")
elif human == 1 and c_choice == "Scessior":
    print("Computer Won the Game")

else:
    print("Game Draw!")

    