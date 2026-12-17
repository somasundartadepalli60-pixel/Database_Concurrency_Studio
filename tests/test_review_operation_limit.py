import unittest
from engine import simulate


class SimulatorRegression(unittest.TestCase):
    def test_operation_limit(self):
        with self.assertRaises(ValueError):
            simulate([dict(tx="a", action="begin")] * 501)


if __name__ == "__main__":
    unittest.main()
