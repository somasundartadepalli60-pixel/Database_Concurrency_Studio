import unittest
from engine import simulate


class TransactionScenario(unittest.TestCase):
    def test_rollback_then_commit_neg1(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="write", key="x", value=99),
            dict(tx="a", action="rollback"),
            dict(tx="b", action="begin"),
            dict(tx="b", action="write", key="x", value=-1),
            dict(tx="b", action="commit"),
        ])
        self.assertEqual(result["data"]["x"], -1)


if __name__ == "__main__":
    unittest.main()
