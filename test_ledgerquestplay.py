# test_ledgerquestplay.py
"""
Tests for LedgerQuestPlay module.
"""

import unittest
from ledgerquestplay import LedgerQuestPlay

class TestLedgerQuestPlay(unittest.TestCase):
    """Test cases for LedgerQuestPlay class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = LedgerQuestPlay()
        self.assertIsInstance(instance, LedgerQuestPlay)
        
    def test_run_method(self):
        """Test the run method."""
        instance = LedgerQuestPlay()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
