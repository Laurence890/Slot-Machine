import os
import colorama
from colorama import Fore, Back, Style
import random
import time
import msvcrt
import pygame

def bgm():
    pygame.mixer.init()
    pygame.mixer.music.load("music/paradise.mp3")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)

def move_cursor(row, column):
    print(f"\033[{row};{column}H", end="", flush=True)

def clear_row(row, column):
    move_cursor(row, column)
    print("\033[2K", end="") # clear row

def draw_block(row, column, lines):
    for index, text in enumerate(lines):
        move_cursor(row + index, column)
        print(text)

def spin():
    # symbols = ['7', '@', '$', '!', '?', '*']
    weighted_distribution = [6, 6, 7, 10, 22, 49]
    spin_result = random.choices(symbols, weighted_distribution, k = 3)
    return spin_result

def animate_spin(spin_result):
    j = 0
    k = 0
    l = 0
    for i in range(37):
        if j < 10 or symbols[(j + 1) % len(symbols)] != spin_result[0]:
            j += 1
        if k < 20 or symbols[(k + 2) % len(symbols)] != spin_result[1]:
            k += 1
        if l < 30 or symbols[l % len(symbols)] != spin_result[2]:
            l += 1

        draw_block(9, 50, [
            "-" * 25,
            "|                       |",
            f"|      {slot_machine_msg}     |",
            "|                       |",
            "-" * 25,
            "|       |       |       |",
            f"|   {symbols[j % len(symbols)]}   |   {symbols[(k + 1) % len(symbols)]}   |   {symbols[(l + 2) % len(symbols)]}   |",
            "|       |       |       |",
            f"|   {symbols[(j + 1) % len(symbols)]}   |   {symbols[(k + 2) % len(symbols)]}   |   {symbols[l % len(symbols)]}   |",
            "|       |       |       |",
            f"|   {symbols[(j + 2) % len(symbols)]}   |   {symbols[k % len(symbols)]}   |   {symbols[(l + 1) % len(symbols)]}   |",
            "|       |       |       |",
            "-" * 25
        ])

        time.sleep(0.10)

def animate_winnings(balance, winnings):
    print("\033[?25l", end="", flush=True)
    for credits in range(balance, balance + winnings + 1):
        clear_row(2,1) # cursor aligned with the current balance
        print(f"Current Balance: {credits}", end="")
        time.sleep(0.05)

    balance += winnings

    for i in range(3):
        move_cursor(2,1) # cursor aligned with the current balance
        print("" + " " * 30, end="")
        time.sleep(0.25)

        move_cursor(2,1) # cursor aligned with the current balance
        print(f"Current Balance: {balance}", end="")
        time.sleep(0.25)
    
    return balance

def deduct_balance(balance, current_bet):
    print("\033[?25l", end="", flush=True) # hide cursor during deduction
    for credits in range(balance, balance - current_bet - 1, -1):
        clear_row(2,1) # cursor aligned with the current balance
        print(f"Current Balance: {credits}", end="")
        time.sleep(0.05)

    balance -= current_bet
    return balance

def payout(spin_result, bet):
    if spin_result[0] == spin_result[1] == spin_result[2]:
        print("You won!")
        return bet * 10
    else:
        print("You lost!")
        return 0
    
symbols = [Fore.LIGHTRED_EX + '7' + Style.RESET_ALL, Fore.LIGHTBLUE_EX + '@' + Style.RESET_ALL, Fore.LIGHTGREEN_EX + '$' + Style.RESET_ALL,
           Fore.LIGHTMAGENTA_EX +'!' + Style.RESET_ALL, Fore.YELLOW + '?' + Style.RESET_ALL, Fore.LIGHTCYAN_EX + '*' + Style.RESET_ALL]
slot_machine_msg = Fore.LIGHTYELLOW_EX + "Spin To Win!" + Style.RESET_ALL
balance = 1000
current_bet = 3
width = os.get_terminal_size().columns
title = "Go Big or Go Home!"
title_len = len(title)
os.system('cls')
# draw_block(12, 50, [
#     "-----------",
#     f"{symbols[0]} | {symbols[1]} | {symbols[2]}",
#     f"{symbols[3]} | {symbols[4]} | {symbols[5]}",
#     f"{symbols[5]} | {symbols[2]} | {symbols[1]}",
#     "-----------"
# ])

bgm()

while 1:
    draw_block(1, 1, [
        "----------------------------",
        f"Current Balance: {balance}",
        f"Current Bet: {current_bet}",
        "----------------------------"
    ])
    
    move_cursor(25,40) # cursor aligned with slot machine
    while msvcrt.kbhit():
        msvcrt.getch()
    print("\033[?25h", end="", flush=True) # show cursor during menu
    choice = str(input("[ENTER] Spin   [B] Change Bet   [Q] Quit: "))
    if choice == "":
        clear_row(25,10)
    elif choice.capitalize() == "B":
        clear_row(25,40)
        current_bet = int(input("Enter new bet: "))
        clear_row(25,10)
        clear_row(3,1) # update current_bet print statement
        print(f"Current Bet: {current_bet}")
    elif choice.capitalize() == "Q":
        break

    if current_bet > balance:
        print("Insufficient funds!")
        continue
        
    elif current_bet <= 0:
        print("Must be greater than 0!")
        continue

    clear_row(25,1)
    # balance -= current_bet
    balance = deduct_balance(balance, current_bet)
    spin_result = spin()
    animate_spin(spin_result)
    winnings = payout(spin_result, current_bet)
    balance = animate_winnings(balance, winnings)
    move_cursor(25, 10)