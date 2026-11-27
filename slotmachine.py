import os
# from colorama import Fore, Back, Style
import random
import time

def spin():
    symbols = ['7', '!', '$', '#', '@']
    spin_result = []
    for i in range(3):
        spin_result.append(random.choice(symbols))
    return spin_result

def break_time():
    print("\n")
    print("Would you like to play again?")
    x = input("Press y to play again or n to exit: ")
    if x == "y":
        return True

def payout(spin_result, bet):
    if spin_result[0] == spin_result[1] == spin_result[2]:
        print("You won!")
        return bet * 10
    else:
        print("You lost!")
        return 0


def animate_balance(balance, winnings):
    for credits in range(balance, balance + winnings + 1):
        print(f"\rCurrent Balance: {credits}", end="")
        time.sleep(0.05)

    balance += winnings

    for i in range(3):
        print("\r" + " " * 30, end="")
        time.sleep(0.5)
        
        print(f"\rCurrent Balance: {balance}", end="")
        time.sleep(0.5)
    
    return balance  

balance = 1000

while 1:
    os.system("cls")
    print("****************************")
    print("Welcome to the Slot Machine!")
    print(f"Current balance: {balance}")
    print("****************************")
    bet = int(input("Enter your bet amount: "))

    if bet > balance:
        print("Insufficient funds!")
        continue
    elif bet <= 0:
        print("Must be greater than 0!")
        continue

    balance -= bet
    spin_result = spin()
    print(" | ".join(spin_result))
    winnings = payout(spin_result, bet)
    balance = animate_balance(balance, winnings)
    break_time()