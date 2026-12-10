import os
import colorama
from colorama import Fore, Back, Style

def move_cursor(row, column):
    print(f"\033[{row};{column}H", end="", flush=True)

def clear_row(row, column): # doesnt consider the column, only row
    move_cursor(row, column)
    print("\033[2K", end="") # clear row

def draw_block(row, column, lines):
    for index, text in enumerate(lines):
        move_cursor(row + index, column)
        print(text)


def shop(balance, unlocked_deco):
    os.system('cls')
    print("\033[?25l", end="", flush=True)

    shop_msg = Fore.YELLOW + "SHOP" + Style.RESET_ALL

    while 1:
        draw_block(9, 40, [
                "-" * 25,
                "|                       |",
                f"|      {shop_msg.center(23)}     |",
                "|                       |",
                "-" * 25,
                "|       |       |       |",
                f"|   ❤️  |   🍰  |   💎  |",
                "|       |       |       |",
                "-" * 25
            ])

        choice = input("q")
        if choice == "q":
            return balance, unlocked_deco