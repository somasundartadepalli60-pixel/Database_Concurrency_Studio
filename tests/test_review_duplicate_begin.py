import unittest
from engine import simulate


class SimulatorRegression(unittest.TestCase):
    def test_duplicate_begin(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="begin"),
        ])
        self.assertEqual(result["events"][-1]["status"], "already active")


if __name__ == "__main__":
    unittest.main()
