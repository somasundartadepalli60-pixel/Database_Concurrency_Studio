import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 'writer0', 'action': 'begin'}, {'tx': 'writer0', 'action': 'write', 'key': 'counter', 'value': 0}, {'tx': 'writer0', 'action': 'commit'}, {'tx': 'writer1', 'action': 'begin'}, {'tx': 'writer1', 'action': 'write', 'key': 'counter', 'value': 1}, {'tx': 'writer1', 'action': 'commit'}]
        result = simulate(operations)
        self.assertEqual(len(result["log"]), 2)
        self.assertEqual(result["data"]["counter"], 1)
        self.assertEqual(result["log"][0]["before"], None)
        self.assertEqual([x["after"] for x in result["log"]], list(range(2)))
        self.assertEqual(result["active"], [])

