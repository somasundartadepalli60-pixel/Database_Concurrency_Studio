import unittest
from engine import simulate


class SimulatorRegression(unittest.TestCase):
    def test_rollback_log(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="write", key="x", value=10),
            dict(tx="a", action="rollback"),
        ])
        self.assertEqual(result["log"], [])
        self.assertEqual(result["data"], {})


if __name__ == "__main__":
    unittest.main()
