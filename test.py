import os
import colorama
from colorama import Fore, Back, Style
import time

os.system('cls')

width = os.get_terminal_size().columns
title = "Go Big or Go Home!"
title_len = len(title)
text = Fore.LIGHTRED_EX + "text here" + Style.RESET_ALL

def move_cursor(row, column):
    print(f"\033[{row};{column}H", end="", flush=True)

def draw_block(row, column, lines):
    for index, text in enumerate(lines):
        move_cursor(row + index, column)
        print(text)
        
# draw_block(5, 50, [
#     "----------------------------",
#     f"-        {text}         -",
#     "----------------------------"
# ])


while 1:
    draw_block(1, (width - title_len) // 2 + 1, [
            f"* * * * {title} * * * *"
        ])
    input = str(input("press q to quit:"))
    if input == "q":
        break
    for text in range(5):
        draw_block(5, 50, [
            "----------------------------",
            f"-        {text}         -",
            "----------------------------"
        ])

        time.sleep(0.5)
    