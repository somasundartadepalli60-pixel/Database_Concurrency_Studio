import unittest
from engine import simulate


class SimulatorRegression(unittest.TestCase):
    def test_deadlock_cycle(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="b", action="begin"),
            dict(tx="a", action="write", key="x", value=1),
            dict(tx="b", action="write", key="y", value=2),
            dict(tx="a", action="read", key="y"),
            dict(tx="b", action="read", key="x"),
        ])
        self.assertEqual(result["events"][-1]["status"], "deadlock")


if __name__ == "__main__":
    unittest.main()
