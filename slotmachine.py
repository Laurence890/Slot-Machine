import os
# from colorama import Fore, Back, Style
import random
import time

symbols = ['7', '@', '$', '%', '&']

def move_cursor(row, column):
    print(f"\033[{row};{column}H", end="", flush=True)

def draw_block(row, column, lines):
    for index, text in enumerate(lines):
        move_cursor(row + index, column)
        print(text)

def spin():
    spin_result = []    
    for i in range(3):
        spin_result.append(random.choice(symbols))
    return spin_result

def animate_spin(spin_result):
    j = 0
    k = 0
    l = 0
    for i in range(35):
        if j < 10 or symbols[(j + 1) % len(symbols)] != spin_result[0]:
            j += 1
        if k < 20 or symbols[(k + 2) % len(symbols)] != spin_result[1]:
            k += 1
        if l < 30 or symbols[l % len(symbols)] != spin_result[2]:
            l += 1

        draw_block(12, 10, [
            "---------------",
            f"{symbols[j % len(symbols)]} |  {symbols[(k + 1) % len(symbols)]}  |  {symbols[(l + 2) % len(symbols)]}",
            f"{symbols[(j + 1) % len(symbols)]} |  {symbols[(k + 2) % len(symbols)]}  |  {symbols[l % len(symbols)]}",
            f"{symbols[(j + 2) % len(symbols)]} |  {symbols[k % len(symbols)]}  |  {symbols[(l + 1) % len(symbols)]}",
            "---------------"
        ])

        time.sleep(0.20)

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

# print("\033[?25l", end="", flush=True)
balance = 1000
os.system('cls')

while 1:
    #os.system('cls')

    draw_block(5, 10, [
        "****************************",
        "Welcome to the Slot Machine!",
        f"Current balance: {balance}",
        "****************************"
    ])

    move_cursor(10,10)
    bet = int(input("Enter your bet amount: "))

    if bet > balance:
        print("Insufficient funds!")
        continue
    elif bet <= 0:
        print("Must be greater than 0!")
        continue

    balance -= bet
    spin_result = spin()
    animate_spin(spin_result)
    print(" | ".join(spin_result))
    winnings = payout(spin_result, bet)
    balance = animate_balance(balance, winnings)
    break_time()