import unittest
from oos import calculate_oos_loss


class TestOosLoss(unittest.TestCase):
    def test_worked_example(self):
        r = calculate_oos_loss(price=499, avg_daily_units=20, oos_days=7,
                               margin_pct=25)
        self.assertEqual(r["lost_units"], 140)
        self.assertEqual(r["lost_gmv"], 69860)
        self.assertEqual(r["lost_contribution"], 17465)
        self.assertEqual(r["daily_lost_gmv"], 9980)

    def test_zero_days_no_loss(self):
        r = calculate_oos_loss(499, 20, 0, 25)
        self.assertEqual(r["lost_gmv"], 0)
        self.assertEqual(r["lost_contribution"], 0)

    def test_fractional_daily_units(self):
        r = calculate_oos_loss(100, 2.5, 4, 10)
        self.assertEqual(r["lost_units"], 10)
        self.assertEqual(r["lost_gmv"], 1000)
        self.assertEqual(r["lost_contribution"], 100)

    def test_invalid_inputs(self):
        for args in [(-1, 20, 7, 25), (499, -1, 7, 25),
                     (499, 20, -1, 25), (499, 20, 7, 101)]:
            with self.assertRaises(ValueError):
                calculate_oos_loss(*args)


if __name__ == "__main__":
    unittest.main()
