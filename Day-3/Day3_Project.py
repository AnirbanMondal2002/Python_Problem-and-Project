print("Welcome to Treasure Island. Your Mission is to find the treasure.")
direc = input("Which direction you go? left or right :")
if direc == "left":
    swim= input("Now there is a Lake in the middle of icland.. Your are in lake what you do? swim or wait: ")
    if swim == "wait":
        door = input("Now to cross the River using Boat, and Now Choose which door you want red, blue,yellow : ")
        if door == "yellow":
             print("Congratulation!! You won the game.")
        elif door == "red":
            print("Burned by fire.Game Over.")
        else:
            print("Eaten by beasts.Game Over.")     
    else:
        print("Attacked by trout. Game Over")
       
else:
    print("Sorry! Gave Over !! You don't find the Treasure")
