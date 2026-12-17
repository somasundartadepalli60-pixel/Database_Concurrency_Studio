import unittest
from engine import simulate


class TransactionScenario(unittest.TestCase):
    def test_multiple_keys_999(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="write", key="x", value=999),
            dict(tx="a", action="write", key="y", value=20),
            dict(tx="a", action="write", key="z", value=30),
            dict(tx="a", action="commit"),
        ])
        self.assertEqual(result["data"]["x"], 999)
        self.assertEqual(result["data"]["y"], 20)
        self.assertEqual(result["data"]["z"], 30)


if __name__ == "__main__":
    unittest.main()
