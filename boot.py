import msvcrt

menu = ["[1] Spin Again!", "[2] Edit Bet", "[3] Quit"]
select = 0

while 1:
    arrow = msvcrt.getch()
    for index, option in enumerate(menu):
        if arrow == b'\r':
            select += 1
        if arrow == b'H':
            select += 1
        if arrow == b'\x03':
            break
        print(select)
