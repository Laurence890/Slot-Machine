import unittest
from slotmachine import deduct_balance, symbols, payout, animate_winnings

class TestSlotMachine(unittest.TestCase):

    def setUp(self):
        self.balance = 100
        self.bet = 3
        self.winnings = 50

    def test_deduct_balance(self):
        expected = 97
        result = deduct_balance(self.balance, self.bet)
        self.assertEqual(result, expected)

    def test_payout(self):
        expected = 15
        result = payout([symbols[5]] * 3, self.bet)
        self.assertEqual(result, expected)

    def test_animate_winnings(self):
        expected = 150
        result = animate_winnings(self.balance, self.winnings)
        self.assertEqual(result, expected)

if __name__ == "__main__":
    unittest.main(verbosity = 3)