import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 'owner', 'action': 'begin'}, {'tx': 'owner', 'action': 'write', 'key': 'shared', 'value': 2}, {'tx': 'waiter0', 'action': 'begin'}, {'tx': 'waiter0', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter0', 'action': 'commit'}, {'tx': 'waiter1', 'action': 'begin'}, {'tx': 'waiter1', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter1', 'action': 'commit'}, {'tx': 'owner', 'action': 'commit'}, {'tx': 'waiter0', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter0', 'action': 'commit'}, {'tx': 'waiter1', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter1', 'action': 'commit'}]
        result = simulate(operations)
        self.assertEqual(result["metrics"]["blocked"], 4)
        self.assertEqual(result["data"]["shared"], 2)
        self.assertEqual(result["active"], [])
        self.assertEqual(result["events"][-1]["locks"], {})

