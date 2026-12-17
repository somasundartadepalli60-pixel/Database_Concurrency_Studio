import unittest
from engine import simulate


class SimulatorRegression(unittest.TestCase):
    def test_lock_release(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="write", key="x", value=1),
            dict(tx="a", action="rollback"),
        ])
        self.assertEqual(result["events"][-1]["locks"], {})


if __name__ == "__main__":
    unittest.main()
