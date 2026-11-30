import os

os.system('cls')

width = os.get_terminal_size().columns
title = "Go Big or Go Home!"
title_len = len(title)

def move_cursor(row, column):
    print(f"\033[{row};{column}H", end="", flush=True)

def draw_block(row, column, lines):
    for index, text in enumerate(lines):
        move_cursor(row + index, column)
        print(text)


while 1:
    draw_block(1, (width - title_len) // 2 + 1, [
            f"* * * * {title} * * * *"
        ])