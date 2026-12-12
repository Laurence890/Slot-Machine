import os
import colorama
from colorama import Fore, Back, Style
import msvcrt
import time
import random
from slotmachine import move_cursor, clear_row, draw_block

def move_cursor(row, column):
    print(f"\033[{row};{column}H", end="", flush=True)

def clear_row(row, column): # doesnt consider the column, only row
    move_cursor(row, column)
    print("\033[2K", end="") # clear row

def draw_block(row, column, lines):
    for index, text in enumerate(lines):
        move_cursor(row + index, column)
        print(text)

def thanks_msg():
    print("\033[?25l", end="", flush=True)

    draw_block(28, 28, [
        f"|{'Much Obliged!'.center(51)}|"
    ])

    time.sleep(3)

def deduct_item(balance, shop_item):
    print("\033[?25l", end="", flush=True) # hide cursor during deduction
    for credits in range(balance, balance - shop_item - 1, -1):
        clear_row(2,1) # cursor aligned with the current balance
        print(f"Current Balance: {credits}", end="")
        time.sleep(0.05)

    balance -= shop_item
    return balance

def shop(balance, unlocked_deco):
    os.system('cls')
    print("\033[?25l", end="", flush=True)

    shop_msg = Fore.YELLOW + "Welcome to the Shop!".center(23) + Style.RESET_ALL
    heart = 20
    cake = 50
    diamond = 300
    
    while 1:
        draw_block(1, 1, [
                "-" * 25,
                f"Current Balance: {balance}",
                "-" * 25
            ])

        draw_block(9, 40, [
                "-" * 25,
                "|                       |",
                f"|{shop_msg}|",
                "|                       |",
                "-" * 25,
                "|       |       |       |",
                f"|  ❤️   |  🍰   |  💎   |",
                "|       |       |       |",
                "-" * 25,
                "|       |       |       |",
                f"|  {Fore.LIGHTGREEN_EX}$20{Style.RESET_ALL}  |  {Fore.LIGHTGREEN_EX}$50{Style.RESET_ALL}  | {Fore.LIGHTGREEN_EX}$300{Style.RESET_ALL}  |",
                "|       |       |       |",
                "-" * 25     
            ])

        intro_msg = [
                    "Something catch your eye?",
                    "Go on, have a peek!",
                    "Just browsing, huh?"
                    
                ]
            
        draw_block(25, 28, [
            "-" * 53,
            "|                                                   |",
            "|                                                   |",
            f"|{random.choice(intro_msg).center(51)}|",
            "|                                                   |",
            "|                                                   |",
            "-" * 53
            ])

        move_cursor(23,30) # cursor aligned with slot machine
        while msvcrt.kbhit():
            msvcrt.getch()

        print("\033[?25h", end="", flush=True) # show cursor during menu

        try:
            choice = str(input("[H] Heart   [C] Cake   [D] Diamond   [R] Return: "))
            if choice not in ["h", "H", "c", "C", "d", "D", "r", "R"]:
                print("\033[?25l", end="", flush=True) # hide cursor from menu
                raise ValueError("Don't try anything funny!")

            if choice.upper() == "H":
                clear_row(23,1)
                if "❤️" in unlocked_deco:
                    raise ValueError("Don't you have this already?")

                elif balance >= heart:
                    balance = deduct_item(balance, heart)
                    thanks_msg()
                    unlocked_deco.append("❤️")
                    continue
                else:
                    raise ValueError("I wish I could but I can't, pal...")

            elif choice.upper() == "C":
                 clear_row(23,1)
                 if "🍰" in unlocked_deco:
                     raise ValueError("The cake is a lie...")

                 elif balance >= cake:
                     balance = deduct_item(balance, cake)
                     thanks_msg()
                     unlocked_deco.append("🍰")
                     continue

                 else:
                     raise ValueError("That won't cut it I'm afraid...")

            elif choice.upper() == "D":
                 clear_row(23,1)
                 if "💎" in unlocked_deco:
                     raise ValueError("Yeah, nice try.")
                 
                 elif balance >= diamond:
                    balance = deduct_item(balance, diamond)
                    thanks_msg()
                    unlocked_deco.append("💎")
                    continue
                 else:
                     raise ValueError("Come back when you've got enough!")
                 
            elif choice.upper() == "R":
                #thanks_msg()
                return balance, unlocked_deco
            
        except ValueError as e:
            print("\033[?25l", end="", flush=True)
            clear_row(23, 1)

            draw_block(28, 28, [
                f"|{str(e).center(51)}|"
            ])

            time.sleep(3)
            continue