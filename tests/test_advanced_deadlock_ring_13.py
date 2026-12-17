import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 't0', 'action': 'begin'}, {'tx': 't1', 'action': 'begin'}, {'tx': 't2', 'action': 'begin'}, {'tx': 't3', 'action': 'begin'}, {'tx': 't4', 'action': 'begin'}, {'tx': 't5', 'action': 'begin'}, {'tx': 't6', 'action': 'begin'}, {'tx': 't7', 'action': 'begin'}, {'tx': 't8', 'action': 'begin'}, {'tx': 't9', 'action': 'begin'}, {'tx': 't10', 'action': 'begin'}, {'tx': 't11', 'action': 'begin'}, {'tx': 't12', 'action': 'begin'}, {'tx': 't0', 'action': 'write', 'key': 'k0', 'value': 0}, {'tx': 't1', 'action': 'write', 'key': 'k1', 'value': 1}, {'tx': 't2', 'action': 'write', 'key': 'k2', 'value': 2}, {'tx': 't3', 'action': 'write', 'key': 'k3', 'value': 3}, {'tx': 't4', 'action': 'write', 'key': 'k4', 'value': 4}, {'tx': 't5', 'action': 'write', 'key': 'k5', 'value': 5}, {'tx': 't6', 'action': 'write', 'key': 'k6', 'value': 6}, {'tx': 't7', 'action': 'write', 'key': 'k7', 'value': 7}, {'tx': 't8', 'action': 'write', 'key': 'k8', 'value': 8}, {'tx': 't9', 'action': 'write', 'key': 'k9', 'value': 9}, {'tx': 't10', 'action': 'write', 'key': 'k10', 'value': 10}, {'tx': 't11', 'action': 'write', 'key': 'k11', 'value': 11}, {'tx': 't12', 'action': 'write', 'key': 'k12', 'value': 12}, {'tx': 't0', 'action': 'read', 'key': 'k1'}, {'tx': 't1', 'action': 'read', 'key': 'k2'}, {'tx': 't2', 'action': 'read', 'key': 'k3'}, {'tx': 't3', 'action': 'read', 'key': 'k4'}, {'tx': 't4', 'action': 'read', 'key': 'k5'}, {'tx': 't5', 'action': 'read', 'key': 'k6'}, {'tx': 't6', 'action': 'read', 'key': 'k7'}, {'tx': 't7', 'action': 'read', 'key': 'k8'}, {'tx': 't8', 'action': 'read', 'key': 'k9'}, {'tx': 't9', 'action': 'read', 'key': 'k10'}, {'tx': 't10', 'action': 'read', 'key': 'k11'}, {'tx': 't11', 'action': 'read', 'key': 'k12'}, {'tx': 't12', 'action': 'read', 'key': 'k0'}]
        result = simulate(operations)
        self.assertEqual(result["metrics"]["deadlock"], 1)
        self.assertEqual(result["events"][-1]["status"], "deadlock")
        self.assertEqual(result["metrics"]["blocked"], 12)

