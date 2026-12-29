import unittest
from study import evaluate
import pandas as pd

class Rail(unittest.TestCase):
    def test_chronological(self):
        df = pd.DataFrame({'date':pd.date_range('2024-01-01', periods=180),
                           'station':['A','B']*90,'disorder_flag':[1,0]*90,
                           'temperature_avg_c':1, 'humidity_avg':2, 'precipitation':0})
        self.assertEqual(evaluate(df)['test_months'],['2024-04','2024-05','2024-06'])
        with self.assertRaises(ValueError):
            evaluate(df.iloc[:5])

    def test_reject_fractional_labels(self):
        frame = pd.DataFrame({"date": pd.date_range("2024-01-01", periods=12, freq="MS"),
                              "disorder_flag": [0, 1, 0.5] * 4})
        with self.assertRaisesRegex(ValueError, "binary"):
            evaluate(frame)
