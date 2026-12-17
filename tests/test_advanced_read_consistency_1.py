import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 'writer', 'action': 'begin'}, {'tx': 'writer', 'action': 'write', 'key': 'key0', 'value': 0}, {'tx': 'writer', 'action': 'read', 'key': 'key0'}, {'tx': 'writer', 'action': 'commit'}]
        result = simulate(operations)
        reads = [e["value"] for e in result["events"] if e["action"] == "read"]
        self.assertEqual(reads, list(range(1)))
        self.assertEqual(len(result["data"]), 1)
        self.assertEqual(len(result["log"]), 1)

