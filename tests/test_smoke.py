from pathlib import Path
import unittest
from streamlit.testing.v1 import AppTest

class SmokeTest(unittest.TestCase):
    def test_synthetic_forecast(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=120).run()
        self.assertEqual(len(app.exception), 0)
        metrics = {m.label: m.value for m in app.metric}
        for label in ["Holdout MAE", "Holdout RMSE", "Weekly baseline MAE"]:
            self.assertGreaterEqual(float(metrics[label]), 0)

if __name__ == "__main__":
    unittest.main()
