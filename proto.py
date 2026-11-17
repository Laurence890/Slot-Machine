
import random
import time

symbols = ["🍒", "🍋", "🍊", "🍇", "🔔"]

for i in range(3):
    row1 = random.choice(symbols)
    row2 = random.choice(symbols)
    row3 = random.choice(symbols)

    print(" | ".join(row1), " | ".join(row2), " | ".join(row3))

    time.sleep(0.25)

print("\n\n  🎰 SPIN COMPLETE!")