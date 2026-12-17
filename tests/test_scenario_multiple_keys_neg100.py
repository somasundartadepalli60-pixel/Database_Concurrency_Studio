import unittest
from engine import simulate


class TransactionScenario(unittest.TestCase):
    def test_multiple_keys_neg100(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="write", key="x", value=-100),
            dict(tx="a", action="write", key="y", value=20),
            dict(tx="a", action="write", key="z", value=30),
            dict(tx="a", action="commit"),
        ])
        self.assertEqual(result["data"]["x"], -100)
        self.assertEqual(result["data"]["y"], 20)
        self.assertEqual(result["data"]["z"], 30)


if __name__ == "__main__":
    unittest.main()
