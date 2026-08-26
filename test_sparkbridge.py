# test_sparkbridge.py
"""
Tests for SparkBridge module.
"""

import unittest
from sparkbridge import SparkBridge

class TestSparkBridge(unittest.TestCase):
    """Test cases for SparkBridge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SparkBridge()
        self.assertIsInstance(instance, SparkBridge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SparkBridge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
