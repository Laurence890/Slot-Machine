import os
# from colorama import Fore, Back, Style
import random

def spin():
    symbol_list = ['🍉', '🍒', '🔔', '🍰', '🧁']
    spin_result = []
    for i in range(3):
        spin_result.append(random.choice(symbol_list))
    return spin_result

def break_time():
    print("would you like to play again?")
    x = input("Press y to play again or n to exit: ")
    if x == "y":
        return True

while 1:
    os.system("cls")
    print("Welcome to the Slot Machine!")
    choice = str(input("Press r to roll!"))
    if choice == "r":
        print(spin())
        if not break_time():
            break
    elif choice == "e":
        break


    

print(list)