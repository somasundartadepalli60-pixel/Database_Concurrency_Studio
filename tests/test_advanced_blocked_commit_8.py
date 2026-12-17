import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 'owner', 'action': 'begin'}, {'tx': 'owner', 'action': 'write', 'key': 'shared', 'value': 8}, {'tx': 'waiter0', 'action': 'begin'}, {'tx': 'waiter0', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter0', 'action': 'commit'}, {'tx': 'waiter1', 'action': 'begin'}, {'tx': 'waiter1', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter1', 'action': 'commit'}, {'tx': 'waiter2', 'action': 'begin'}, {'tx': 'waiter2', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter2', 'action': 'commit'}, {'tx': 'waiter3', 'action': 'begin'}, {'tx': 'waiter3', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter3', 'action': 'commit'}, {'tx': 'waiter4', 'action': 'begin'}, {'tx': 'waiter4', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter4', 'action': 'commit'}, {'tx': 'waiter5', 'action': 'begin'}, {'tx': 'waiter5', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter5', 'action': 'commit'}, {'tx': 'waiter6', 'action': 'begin'}, {'tx': 'waiter6', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter6', 'action': 'commit'}, {'tx': 'waiter7', 'action': 'begin'}, {'tx': 'waiter7', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter7', 'action': 'commit'}, {'tx': 'owner', 'action': 'commit'}, {'tx': 'waiter0', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter0', 'action': 'commit'}, {'tx': 'waiter1', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter1', 'action': 'commit'}, {'tx': 'waiter2', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter2', 'action': 'commit'}, {'tx': 'waiter3', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter3', 'action': 'commit'}, {'tx': 'waiter4', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter4', 'action': 'commit'}, {'tx': 'waiter5', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter5', 'action': 'commit'}, {'tx': 'waiter6', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter6', 'action': 'commit'}, {'tx': 'waiter7', 'action': 'read', 'key': 'shared'}, {'tx': 'waiter7', 'action': 'commit'}]
        result = simulate(operations)
        self.assertEqual(result["metrics"]["blocked"], 16)
        self.assertEqual(result["data"]["shared"], 8)
        self.assertEqual(result["active"], [])
        self.assertEqual(result["events"][-1]["locks"], {})

