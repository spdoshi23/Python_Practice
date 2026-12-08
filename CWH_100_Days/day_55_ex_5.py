# Snake Water Gun
# Snake, Water and Gun is a variation of the children's game "rock-paper-scissors" where players use hand gestures to represent a snake, water, or a gun. 
# The gun beats the snake, the water beats the gun, and the snake beats the water. 
# Write a python program to create a Snake Water Gun game in Python using if-else statements. 
# Do not create any fancy GUI. 
# Use proper functions to check for win.


#                  S  W  G
# computer  =     -1  0  1
# user      = S -1 D  W  L
#             W  0 L  D  W
#             G  1 W  L  D

import random
def check(user_input, computer_input):

    if user_input == "S" and computer_input == "S":
        return "Draw"
    elif user_input == "S" and computer_input == "W":
        return "User wins!"
    elif user_input == "S" and computer_input == "G":
        return "Computer wins!"
    elif user_input == "W" and computer_input == "S":
        return "Computer wins!"
    elif user_input == "W" and computer_input == "W":
        return "Draw"
    elif user_input == "W" and computer_input == "G":
        return "User wins!"
    elif user_input == "G" and computer_input == "S":
        return "User wins!"
    elif user_input == "G" and computer_input == "W":
        return "Computer wins!"
    elif user_input == "G" and computer_input == "G":
        return "Draw"


computer = random.choice(["S", "W", "G"])
user = input("Choose either Snake(S), Water(W), Gun(G), or 0 to Quit:").upper()
while user != "0": 
    if user not in ["S", "W", "G"]:
        print("Invalid input!")
    else:
        print("Computer's choice:", computer)
        print("Your choice:", user)

        result = check(user,computer)

        print(result)

    computer = random.choice(["S", "W", "G"])
    user = input("Choose either Snake(S), Water(W), Gun(G), or 0 to Quit:").upper()


