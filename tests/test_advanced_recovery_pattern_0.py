import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 'tx0', 'action': 'begin'}, {'tx': 'tx0', 'action': 'write', 'key': 'item0', 'value': 0}, {'tx': 'tx0', 'action': 'commit'}, {'tx': 'tx1', 'action': 'begin'}, {'tx': 'tx1', 'action': 'write', 'key': 'item1', 'value': 1}, {'tx': 'tx1', 'action': 'commit'}, {'tx': 'tx2', 'action': 'begin'}, {'tx': 'tx2', 'action': 'write', 'key': 'item2', 'value': 2}, {'tx': 'tx2', 'action': 'commit'}, {'tx': 'tx3', 'action': 'begin'}, {'tx': 'tx3', 'action': 'write', 'key': 'item3', 'value': 3}, {'tx': 'tx3', 'action': 'commit'}, {'tx': 'tx4', 'action': 'begin'}, {'tx': 'tx4', 'action': 'write', 'key': 'item4', 'value': 4}, {'tx': 'tx4', 'action': 'commit'}]
        result = simulate(operations)
        self.assertEqual(result["data"], {'item0': 0, 'item1': 1, 'item2': 2, 'item3': 3, 'item4': 4})
        self.assertEqual(len(result["log"]), 5)
        self.assertEqual(result["active"], [])
        self.assertEqual(result["events"][-1]["locks"], {})

