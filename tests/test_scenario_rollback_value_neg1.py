import unittest
from engine import simulate


class TransactionScenario(unittest.TestCase):
    def test_rollback_value_neg1(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="write", key="x", value=-1),
            dict(tx="a", action="rollback"),
        ])
        self.assertNotIn("x", result["data"])


if __name__ == "__main__":
    unittest.main()
