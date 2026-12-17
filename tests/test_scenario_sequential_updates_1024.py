import unittest
from engine import simulate


class TransactionScenario(unittest.TestCase):
    def test_sequential_updates_1024(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="write", key="x", value=10),
            dict(tx="a", action="commit"),
            dict(tx="b", action="begin"),
            dict(tx="b", action="write", key="x", value=1024),
            dict(tx="b", action="commit"),
        ])
        self.assertEqual(result["data"]["x"], 1024)


if __name__ == "__main__":
    unittest.main()
