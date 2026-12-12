import os
import colorama
from colorama import Fore, Back, Style
import random
import time
import msvcrt
import pygame
from shop import shop

def bgm(song):
    pygame.mixer.music.stop()
    pygame.mixer.music.load(song)
    pygame.mixer.music.set_volume(0.05)
    pygame.mixer.music.play(-1)

def move_cursor(row, column):
    print(f"\033[{row};{column}H", end="", flush=True)

def clear_row(row, column): # doesnt consider the column, only row
    move_cursor(row, column)
    print("\033[2K", end="") # clear row

def draw_block(row, column, lines):
    for index, text in enumerate(lines):
        move_cursor(row + index, column)
        print(text)

def spin():
    # symbols = ['7', '@', '$', '!', '?', '*']
    weighted_distribution = [4, 4, 4, 8, 20, 60]
    spin_result = random.choices(symbols, weighted_distribution, k = 3)
    return spin_result

def animate_spin(spin_result):

    spin_msg = "Spinning..."

    draw_block(25, 28, [
            "-" * 53,
            "|                                                   |",
            "|                                                   |",
            f"|{spin_msg.center(51)}|",
            "|                                                   |",
            "|                                                   |",
            "-" * 53
            ])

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

        draw_block(9, 40, [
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
    rarity_multiplier = [50, 30, 25, 15, 10, 5] # refer to the symbol list. each one will match with the corresponding order
    payout_menu = {}

    for i in range(len(symbols)): # iterates over the symbols list and assigns each symbol to a rarity_mult
        payout_menu[symbols[i]] = rarity_multiplier[i] # dictionary

    if spin_result[0] == spin_result[1] == spin_result[2]:
            return bet * payout_menu[spin_result[0]]
    else: 
        return 0

def display_msg(winnings):
    if winnings > 0:
        for i in range(3):
            move_cursor(7,43) # cursor aligned with the current balance
            print("" + " " * 20, end="")
            time.sleep(0.25)

            move_cursor(7,43)
            print(f"You won {winnings} credits!", end="")
            time.sleep(0.25)

        msg = random.choice(winning_msgs)
        
    else:
        msg = random.choice(losing_msgs)

    draw_block(25, 28, [
    "-" * 53,
    "|                                                   |",
    "|                                                   |",
    f"|{msg.center(51)}|",
    "|                                                   |",
    "|                                                   |",
    "-" * 53
    ])

    time.sleep(2)
    clear_row(7, 43)

    draw_block(28, 28, [
    "|                                                   |"
    ])

def rainbow_text(message):
    colors = [
        Fore.LIGHTRED_EX,
        Fore.YELLOW,
        Fore.LIGHTGREEN_EX,
        Fore.LIGHTCYAN_EX,
        Fore.LIGHTBLUE_EX,
        Fore.LIGHTMAGENTA_EX
    ]

    rainbow = ""

    for color_index, character in enumerate(message):
        rainbow = rainbow + colors[color_index % len(colors)] + character

    return rainbow + Style.RESET_ALL

def draw_casino_game():

    draw_block(9, 40, [
        "-" * 25,
        "|                       |",
        f"|      {slot_machine_msg}     |",
        "|                       |",
        "-" * 25,
        "|       |       |       |",
        f"|   {symbols[0]}   |   {symbols[1]}   |   {symbols[2]}   |",
        "|       |       |       |",
        f"|   {symbols[3]}   |   {symbols[4]}   |   {symbols[5]}   |",
        "|       |       |       |",
        f"|   {symbols[1]}   |   {symbols[2]}   |   {symbols[3]}   |",
        "|       |       |       |",
        "-" * 25
    ])

    draw_block(10, 65, [
        "    #####",
        "   #######",
        "    #####",
        "      |",
        "      |",
        "      |",
        "      |",
        "______|"
    ])

    draw_block(25, 28, [ # draw text box initialization
        "-" * 53,
        "|                                                   |",
        "|                                                   |",
        "|                                                   |",
        "|                                                   |",
        "|                                                   |",
        "-" * 53
        ])

    match_symbols = [s * 3 for s in symbols] # list comprehension

    draw_block(8, 3, [
        "-" * 28,
        f"| {match_symbols[0]} {Fore.LIGHTRED_EX}| Lucky Seven | * 50 {Style.RESET_ALL}|",
        f"| {match_symbols[1]} {Fore.LIGHTBLUE_EX}| Coin        | * 30 {Style.RESET_ALL}|",
        f"| {match_symbols[2]} {Fore.LIGHTGREEN_EX}| Money       | * 25 {Style.RESET_ALL}|",
        f"| {match_symbols[3]} {Fore.LIGHTMAGENTA_EX}| Ex. Mark    | * 15 {Style.RESET_ALL}|",
        f"| {match_symbols[4]} {Fore.YELLOW}| Question    | * 10 {Style.RESET_ALL}|",
        f"| {match_symbols[5]} {Fore.LIGHTCYAN_EX}| Star        | * 5 {Style.RESET_ALL} |",
        "-" * 28
    ])

    free_spin_meter(loss_counter)
    badge_collection(unlocked_deco) # checks this upon returning to the slotmachine.py. else, the missing badges become "?"s

def free_spin_meter(loss_counter):
        meter = "#" * loss_counter
        empty = "-" * (3 - loss_counter)

        if loss_counter == 3:
            status = "FREE SPIN READY!"
        else:
            status = f"{loss_counter}/3 Losses"

        draw_block(17, 3, [
            f"{'Free Spin'.center(27)}",
            f"{' ' * 27}",
            f"           [{Fore.LIGHTGREEN_EX}{meter}{Style.RESET_ALL}{empty}]         ",
            f"{' ' * 27}",
            f"{status.center(27)}"
        ])

def badge_collection(unlocked_deco):
    if "❤️" in unlocked_deco:
        heart = "❤️"
    else:
        heart = "?"
    if "🍰" in unlocked_deco:
        cake = "🍰"
    else:
        cake = "?"
    if "💎" in unlocked_deco:
        diamond = "💎"
    else:
        diamond = "?"

    draw_block(26, 1, [
        f"{'Badge Collection'.center(23)}",
        "                       ",
        f"      [{heart}  {cake}  {diamond}]"
    ])

symbols = [Fore.LIGHTRED_EX + '7' + Style.RESET_ALL, Fore.LIGHTBLUE_EX + '@' + Style.RESET_ALL, Fore.LIGHTGREEN_EX + '$' + Style.RESET_ALL,
           Fore.LIGHTMAGENTA_EX +'!' + Style.RESET_ALL, Fore.YELLOW + '?' + Style.RESET_ALL, Fore.LIGHTCYAN_EX + '*' + Style.RESET_ALL]
balance = 100
current_bet = 3
loss_counter = 0
unlocked_deco = []
slot_machine_msg = rainbow_text("Spin To Win!")
winning_msgs = [
    "I'm really feeling it!!",
    "Awww yeah!!",
    "Woohoo!",
    "Yippee!",
    "Now this is podracing!!"
]
losing_msgs = [
    "Aww darn!",
    "Gahhh! So close!!",
    "Better luck next time!!",
    "The next one is mine!",
    "My wallet is feeling that one....",
    "Awww man!",
    "....."
]

if __name__ == "__main__":
    os.system('cls')
    draw_casino_game()
    pygame.mixer.init()
    bgm("music/casinopolis.mp3")

    while 1:
        clear_row(2,1) # clears the previous balance

        intro_msg = [
                "Take a chance and spin!",
                "Let fate decide!",
                "Feeling lucky today?",
                "Fortune awaits!",
                "Let luck do the talking!"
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
        
        draw_block(1, 1, [
            "-" * 25,
            f"Current Balance: {balance}",
            "                       ",
            f"Current Bet: {current_bet}",
            "-" * 25
        ])
        
        move_cursor(23,28) # cursor aligned with slot machine
        while msvcrt.kbhit():
            msvcrt.getch()
        print("\033[?25h", end="", flush=True) # show cursor during menu
        try:
            choice = str(input("[ENTER] Spin   [B] Change Bet   [S] Shop   [Q] Quit: "))

            if choice not in ["", "B", "b", "Q", "q", "s", "S"]:
                print("\033[?25l", end="", flush=True) # hide cursor from menu
                raise ValueError("Please choose 1 option from the menu!")

            if choice == "":
                if balance <= 0 and loss_counter < 3:
                    raise ValueError("You're out of credits!")

                elif current_bet > balance and loss_counter < 3:
                    raise ValueError("You don't have enough credits for this bet!")
                
                clear_row(23,33) # clears thw menu prompt and prevents the cursor blinking
            elif choice.capitalize() == "B":
                clear_row(23,33) # column is 33 to return cursor to menu

                try:
                    new_bet = int(input("Enter new bet: "))
                except ValueError:
                    print("\033[?25l", end="", flush=True)
                    raise ValueError("Please enter an integer for the bet amount!")

                if new_bet > balance:
                    raise ValueError("You don't have enough credits!")

                elif new_bet <= 0:
                    raise ValueError("Your bet must be greater than zero!")

                current_bet = new_bet
                
                clear_row(23,33) # clears the menu prompt and prevents the cursor blinking
                clear_row(4,1) # update current_bet print statement
                print(f"Current Bet: {current_bet}")

                continue

            elif choice.upper() == "S":
                bgm("music/house.mp3")
                balance, unlocked_deco = shop(balance, unlocked_deco )
                bgm("music/casinopolis.mp3")
                os.system('cls')
                draw_casino_game()
                continue

            elif choice.upper() == "Q":
                break

        except ValueError as e:
                clear_row(23,1) # clears the menu prompt first before printing the error message
                move_cursor(23, 33)
                print(e)
                time.sleep(3)
                clear_row(23,1)
                continue
            
        if current_bet <= 0:
            print("Must be greater than 0!")
            continue

        if loss_counter == 3:
            free_spin = True
        else:
            free_spin = False

        clear_row(23,33)
        
        if free_spin == True:
            print("\033[?25l", end="", flush=True) # hide cursor
            loss_counter = 0
            free_spin_meter(loss_counter)

            move_cursor(7, 43)
            print(Fore.LIGHTGREEN_EX + "FREE SPIN!" + Style.RESET_ALL, end="",flush=True)

            time.sleep(2)

            move_cursor(7, 43)
            print(" " * 30, end="", flush=True)

        else:
            balance = deduct_balance(balance, current_bet)

        spin_result = spin()
        animate_spin(spin_result)
        winnings = payout(spin_result, current_bet)

        if winnings == 0 and not free_spin:
            loss_counter += 1
        free_spin_meter(loss_counter)
        display_msg(winnings)
        balance = animate_winnings(balance, winnings)
        move_cursor(25, 10)