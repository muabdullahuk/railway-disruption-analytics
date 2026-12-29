import unittest


class InputChecks(unittest.TestCase):
    def test_missing_month(self):
        from study import evaluate
        import pandas as pd
        dates = pd.date_range("2024-01-01", periods=7, freq="MS").delete(4)
        with self.assertRaisesRegex(ValueError, "Consecutive"):
            evaluate(pd.DataFrame({"date": dates}))
