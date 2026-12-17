import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 'owner', 'action': 'begin'}, {'tx': 'owner', 'action': 'write', 'key': 'k0', 'value': 0}, {'tx': 'owner', 'action': 'write', 'key': 'k1', 'value': 1}, {'tx': 'owner', 'action': 'write', 'key': 'k2', 'value': 2}, {'tx': 'owner', 'action': 'write', 'key': 'k3', 'value': 3}, {'tx': 'owner', 'action': 'write', 'key': 'k4', 'value': 4}, {'tx': 'owner', 'action': 'write', 'key': 'k5', 'value': 5}, {'tx': 'owner', 'action': 'write', 'key': 'k6', 'value': 6}, {'tx': 'owner', 'action': 'write', 'key': 'k7', 'value': 7}, {'tx': 'owner', 'action': 'write', 'key': 'k8', 'value': 8}, {'tx': 'owner', 'action': 'write', 'key': 'k9', 'value': 9}, {'tx': 'owner', 'action': 'write', 'key': 'k10', 'value': 10}, {'tx': 'reader', 'action': 'begin'}, {'tx': 'reader', 'action': 'read', 'key': 'k0'}, {'tx': 'reader', 'action': 'read', 'key': 'k1'}, {'tx': 'reader', 'action': 'read', 'key': 'k2'}, {'tx': 'reader', 'action': 'read', 'key': 'k3'}, {'tx': 'reader', 'action': 'read', 'key': 'k4'}, {'tx': 'reader', 'action': 'read', 'key': 'k5'}, {'tx': 'reader', 'action': 'read', 'key': 'k6'}, {'tx': 'reader', 'action': 'read', 'key': 'k7'}, {'tx': 'reader', 'action': 'read', 'key': 'k8'}, {'tx': 'reader', 'action': 'read', 'key': 'k9'}, {'tx': 'reader', 'action': 'read', 'key': 'k10'}, {'tx': 'owner', 'action': 'rollback'}, {'tx': 'reader', 'action': 'read', 'key': 'k0'}, {'tx': 'reader', 'action': 'read', 'key': 'k1'}, {'tx': 'reader', 'action': 'read', 'key': 'k2'}, {'tx': 'reader', 'action': 'read', 'key': 'k3'}, {'tx': 'reader', 'action': 'read', 'key': 'k4'}, {'tx': 'reader', 'action': 'read', 'key': 'k5'}, {'tx': 'reader', 'action': 'read', 'key': 'k6'}, {'tx': 'reader', 'action': 'read', 'key': 'k7'}, {'tx': 'reader', 'action': 'read', 'key': 'k8'}, {'tx': 'reader', 'action': 'read', 'key': 'k9'}, {'tx': 'reader', 'action': 'read', 'key': 'k10'}, {'tx': 'reader', 'action': 'commit'}]
        result = simulate(operations)
        self.assertEqual(result["metrics"]["blocked"], 11)
        self.assertEqual(result["data"], {})
        self.assertEqual(result["events"][-1]["locks"], {})
        self.assertEqual(result["active"], [])

