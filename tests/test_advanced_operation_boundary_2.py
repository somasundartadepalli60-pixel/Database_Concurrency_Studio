import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 'transaction0', 'action': 'begin'}, {'tx': 'transaction1', 'action': 'begin'}]
        result = simulate(operations)
        self.assertEqual(len(result["events"]), 2)
        self.assertEqual(len(result["active"]), 2)
        self.assertEqual(result["metrics"]["ok"], 2)
        self.assertEqual(result["events"][-1]["step"], 2)

