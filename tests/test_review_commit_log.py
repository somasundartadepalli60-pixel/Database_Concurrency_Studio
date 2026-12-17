import unittest
from engine import simulate


class SimulatorRegression(unittest.TestCase):
    def test_commit_log(self):
        result = simulate([
            dict(tx="a", action="begin"),
            dict(tx="a", action="write", key="x", value=10),
            dict(tx="a", action="commit"),
        ])
        self.assertEqual(result["log"][-1]["after"], 10)
        self.assertEqual(result["data"]["x"], 10)


if __name__ == "__main__":
    unittest.main()
