import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 'transaction0', 'action': 'begin'}, {'tx': 'transaction1', 'action': 'begin'}, {'tx': 'transaction2', 'action': 'begin'}, {'tx': 'transaction3', 'action': 'begin'}, {'tx': 'transaction4', 'action': 'begin'}, {'tx': 'transaction5', 'action': 'begin'}, {'tx': 'transaction6', 'action': 'begin'}, {'tx': 'transaction7', 'action': 'begin'}, {'tx': 'transaction8', 'action': 'begin'}, {'tx': 'transaction9', 'action': 'begin'}]
        result = simulate(operations)
        self.assertEqual(len(result["events"]), 10)
        self.assertEqual(len(result["active"]), 10)
        self.assertEqual(result["metrics"]["ok"], 10)
        self.assertEqual(result["events"][-1]["step"], 10)

