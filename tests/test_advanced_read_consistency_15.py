import unittest
from engine import simulate

class ConcurrencyRegression(unittest.TestCase):
    def test_scenario(self):
        operations = [{'tx': 'writer', 'action': 'begin'}, {'tx': 'writer', 'action': 'write', 'key': 'key0', 'value': 0}, {'tx': 'writer', 'action': 'read', 'key': 'key0'}, {'tx': 'writer', 'action': 'write', 'key': 'key1', 'value': 1}, {'tx': 'writer', 'action': 'read', 'key': 'key1'}, {'tx': 'writer', 'action': 'write', 'key': 'key2', 'value': 2}, {'tx': 'writer', 'action': 'read', 'key': 'key2'}, {'tx': 'writer', 'action': 'write', 'key': 'key3', 'value': 3}, {'tx': 'writer', 'action': 'read', 'key': 'key3'}, {'tx': 'writer', 'action': 'write', 'key': 'key4', 'value': 4}, {'tx': 'writer', 'action': 'read', 'key': 'key4'}, {'tx': 'writer', 'action': 'write', 'key': 'key5', 'value': 5}, {'tx': 'writer', 'action': 'read', 'key': 'key5'}, {'tx': 'writer', 'action': 'write', 'key': 'key6', 'value': 6}, {'tx': 'writer', 'action': 'read', 'key': 'key6'}, {'tx': 'writer', 'action': 'write', 'key': 'key7', 'value': 7}, {'tx': 'writer', 'action': 'read', 'key': 'key7'}, {'tx': 'writer', 'action': 'write', 'key': 'key8', 'value': 8}, {'tx': 'writer', 'action': 'read', 'key': 'key8'}, {'tx': 'writer', 'action': 'write', 'key': 'key9', 'value': 9}, {'tx': 'writer', 'action': 'read', 'key': 'key9'}, {'tx': 'writer', 'action': 'write', 'key': 'key10', 'value': 10}, {'tx': 'writer', 'action': 'read', 'key': 'key10'}, {'tx': 'writer', 'action': 'write', 'key': 'key11', 'value': 11}, {'tx': 'writer', 'action': 'read', 'key': 'key11'}, {'tx': 'writer', 'action': 'write', 'key': 'key12', 'value': 12}, {'tx': 'writer', 'action': 'read', 'key': 'key12'}, {'tx': 'writer', 'action': 'write', 'key': 'key13', 'value': 13}, {'tx': 'writer', 'action': 'read', 'key': 'key13'}, {'tx': 'writer', 'action': 'write', 'key': 'key14', 'value': 14}, {'tx': 'writer', 'action': 'read', 'key': 'key14'}, {'tx': 'writer', 'action': 'commit'}]
        result = simulate(operations)
        reads = [e["value"] for e in result["events"] if e["action"] == "read"]
        self.assertEqual(reads, list(range(15)))
        self.assertEqual(len(result["data"]), 15)
        self.assertEqual(len(result["log"]), 15)

