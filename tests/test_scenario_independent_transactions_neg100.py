import unittest
from engine import simulate


class TransactionScenario(unittest.TestCase):
    def test_independent_transactions_neg100(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="b", action="begin"),
            dict(tx="a", action="write", key="x", value=-100),
            dict(tx="b", action="write", key="y", value=50),
            dict(tx="a", action="commit"),
            dict(tx="b", action="commit"),
        ])
        self.assertEqual(result["data"]["x"], -100)
        self.assertEqual(result["data"]["y"], 50)


if __name__ == "__main__":
    unittest.main()
