import time

balance = 100
winning = 70

for credits in range(balance, balance + winning + 1):
    print(f"\rCurrent Balance: {credits}", end="", flush=True)
    time.sleep(0.1)

balance += winning
# print(credits)