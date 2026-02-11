# ==========================
# Step 7: Unit Testing
# ==========================
import unittest
from finance import Finance

class TestFinance(unittest.TestCase):
    def test_profit(self):
        f = Finance()
        f.add_revenue(1000)
        f.add_expense(200)
        self.assertEqual(f.profit(), 800)

    def test_30_day_debtor(self):
        f = Finance()
        f.add_debtor("John", 500, 35)
        self.assertIn("John", f.get_30_day_debtors())

if __name__ == "__main__":
    unittest.main()
