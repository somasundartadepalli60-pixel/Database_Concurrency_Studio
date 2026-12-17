import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 'owner', 'action': 'begin'}, {'tx': 'owner', 'action': 'write', 'key': 'k0', 'value': 0}, {'tx': 'owner', 'action': 'write', 'key': 'k1', 'value': 1}, {'tx': 'owner', 'action': 'write', 'key': 'k2', 'value': 2}, {'tx': 'owner', 'action': 'write', 'key': 'k3', 'value': 3}, {'tx': 'owner', 'action': 'write', 'key': 'k4', 'value': 4}, {'tx': 'reader', 'action': 'begin'}, {'tx': 'reader', 'action': 'read', 'key': 'k0'}, {'tx': 'reader', 'action': 'read', 'key': 'k1'}, {'tx': 'reader', 'action': 'read', 'key': 'k2'}, {'tx': 'reader', 'action': 'read', 'key': 'k3'}, {'tx': 'reader', 'action': 'read', 'key': 'k4'}, {'tx': 'owner', 'action': 'rollback'}, {'tx': 'reader', 'action': 'read', 'key': 'k0'}, {'tx': 'reader', 'action': 'read', 'key': 'k1'}, {'tx': 'reader', 'action': 'read', 'key': 'k2'}, {'tx': 'reader', 'action': 'read', 'key': 'k3'}, {'tx': 'reader', 'action': 'read', 'key': 'k4'}, {'tx': 'reader', 'action': 'commit'}]
        result = simulate(operations)
        self.assertEqual(result["metrics"]["blocked"], 5)
        self.assertEqual(result["data"], {})
        self.assertEqual(result["events"][-1]["locks"], {})
        self.assertEqual(result["active"], [])

