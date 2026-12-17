import unittest
from engine import simulate


class TransactionScenario(unittest.TestCase):
    def test_uncommitted_value_neg100(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="write", key="x", value=-100),
        ])
        self.assertNotIn("x", result["data"])


if __name__ == "__main__":
    unittest.main()
