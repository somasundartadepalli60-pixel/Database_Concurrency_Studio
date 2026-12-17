import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 'writer0', 'action': 'begin'}, {'tx': 'writer0', 'action': 'write', 'key': 'counter', 'value': 0}, {'tx': 'writer0', 'action': 'commit'}, {'tx': 'writer1', 'action': 'begin'}, {'tx': 'writer1', 'action': 'write', 'key': 'counter', 'value': 1}, {'tx': 'writer1', 'action': 'commit'}, {'tx': 'writer2', 'action': 'begin'}, {'tx': 'writer2', 'action': 'write', 'key': 'counter', 'value': 2}, {'tx': 'writer2', 'action': 'commit'}, {'tx': 'writer3', 'action': 'begin'}, {'tx': 'writer3', 'action': 'write', 'key': 'counter', 'value': 3}, {'tx': 'writer3', 'action': 'commit'}, {'tx': 'writer4', 'action': 'begin'}, {'tx': 'writer4', 'action': 'write', 'key': 'counter', 'value': 4}, {'tx': 'writer4', 'action': 'commit'}, {'tx': 'writer5', 'action': 'begin'}, {'tx': 'writer5', 'action': 'write', 'key': 'counter', 'value': 5}, {'tx': 'writer5', 'action': 'commit'}, {'tx': 'writer6', 'action': 'begin'}, {'tx': 'writer6', 'action': 'write', 'key': 'counter', 'value': 6}, {'tx': 'writer6', 'action': 'commit'}, {'tx': 'writer7', 'action': 'begin'}, {'tx': 'writer7', 'action': 'write', 'key': 'counter', 'value': 7}, {'tx': 'writer7', 'action': 'commit'}, {'tx': 'writer8', 'action': 'begin'}, {'tx': 'writer8', 'action': 'write', 'key': 'counter', 'value': 8}, {'tx': 'writer8', 'action': 'commit'}, {'tx': 'writer9', 'action': 'begin'}, {'tx': 'writer9', 'action': 'write', 'key': 'counter', 'value': 9}, {'tx': 'writer9', 'action': 'commit'}]
        result = simulate(operations)
        self.assertEqual(len(result["log"]), 10)
        self.assertEqual(result["data"]["counter"], 9)
        self.assertEqual(result["log"][0]["before"], None)
        self.assertEqual([x["after"] for x in result["log"]], list(range(10)))
        self.assertEqual(result["active"], [])

