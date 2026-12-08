import unittest
from app import retrieve
class RetrievalTest(unittest.TestCase):
    def test_match(self):
        self.assertEqual(retrieve("kafka", ["kafka streaming", "react components"]), ["kafka streaming"])
