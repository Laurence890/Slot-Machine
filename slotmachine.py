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
    # symbols = ['7', '@', '$', '%', '&']
    weighted_distribution = [5, 10, 20, 25, 40]
    spin_result = random.choices(symbols, weighted_distribution, k = 3)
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

        time.sleep(0.10)

def animate_balance(balance, winnings):
    print("\033[?25l", end="", flush=True)
    for credits in range(balance, balance + winnings + 1):
        move_cursor(7,10)
        print(f"Current Balance: {credits}", end="")
        time.sleep(0.05)

    balance += winnings

    for i in range(3):
        move_cursor(7,10)
        print("" + " " * 30, end="")
        time.sleep(0.25)

        move_cursor(7,10)
        print(f"Current Balance: {balance}", end="")
        time.sleep(0.25)
    
    return balance 

# def break_time():
#     x = input("Press ENTER to spin again, otherwise press 'q' to quit")
#     if x == "":
#         # bet = bet
#         os.system("cls")
#         return True
#     else:
#         return False

def payout(spin_result, bet):
    if spin_result[0] == spin_result[1] == spin_result[2]:
        print("You won!")
        return bet * 10
    else:
        print("You lost!")
        return 0

def clear_row(row, column):
    move_cursor(row, column)
    print("\033[2K", end="", flush=True) # clear row
 

balance = 1000
current_bet = 3
os.system('cls')

while 1:
    draw_block(5, 10, [
        "****************************",
        "Welcome to the Slot Machine!",
        f"Current balance: {balance}",
        f"Current bet: {current_bet}",
        "****************************"
    ])
    
    move_cursor(18,10)
    choice = str(input("Press 'Enter' to spin or press 'e' place a different bet: "))
    if choice == "":
        clear_row(18,10)
    elif choice == "e":
        clear_row(18,10)
        current_bet = int(input("Enter new bet: "))
        clear_row(18,10)

   

    if current_bet > balance:
        print("Insufficient funds!")
        
    elif current_bet <= 0:
        print("Must be greater than 0!")
        continue

    balance -= current_bet
    spin_result = spin()
    animate_spin(spin_result)
    winnings = payout(spin_result, current_bet)
    balance = animate_balance(balance, winnings)
    move_cursor(19, 10)
    # # resume = break_time()
    # if resume == True:
    #     continue
    # else:
    #     break