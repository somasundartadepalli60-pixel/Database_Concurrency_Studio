import unittest
from engine import simulate


class TransactionScenario(unittest.TestCase):
    def test_uncommitted_value_999(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="write", key="x", value=999),
        ])
        self.assertNotIn("x", result["data"])


if __name__ == "__main__":
    unittest.main()
