import unittest
from engine import simulate


class TransactionScenario(unittest.TestCase):
    def test_overwrite_value_neg1(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="write", key="x", value=5),
            dict(tx="a", action="write", key="x", value=-1),
            dict(tx="a", action="commit"),
        ])
        self.assertEqual(result["data"]["x"], -1)


if __name__ == "__main__":
    unittest.main()
