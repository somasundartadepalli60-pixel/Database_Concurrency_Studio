import unittest
from engine import simulate


class SimulatorRegression(unittest.TestCase):
    def test_inactive_commit(self):
        result = simulate([
            dict(tx="a", action="commit"),
        ])
        self.assertEqual(result["events"][-1]["status"], "not active")


if __name__ == "__main__":
    unittest.main()
