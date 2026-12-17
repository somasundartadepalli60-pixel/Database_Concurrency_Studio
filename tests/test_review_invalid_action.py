import unittest
from engine import simulate


class SimulatorRegression(unittest.TestCase):
    def test_invalid_action(self):
        with self.assertRaises(ValueError):
            simulate([dict(tx="a", action="invalid")])


if __name__ == "__main__":
    unittest.main()
