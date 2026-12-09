# test_cryptopaygateway.py
"""
Tests for CryptoPayGateway module.
"""

import unittest
from cryptopaygateway import CryptoPayGateway

class TestCryptoPayGateway(unittest.TestCase):
    """Test cases for CryptoPayGateway class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoPayGateway()
        self.assertIsInstance(instance, CryptoPayGateway)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoPayGateway()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
