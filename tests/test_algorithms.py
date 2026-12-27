"""This module contains tests for the design patterns."""

import unittest

from pyfunctions import algorithms


class TestSearch(unittest.TestCase):
    def setUp(self):
        self.array = ["apple", "BANANA", "cherry"]   
    
    def test_search_positive_path(self):        
        self.assertTrue(algorithms.search("banana", self.array,), "search function for positive path is not working")
       
    def test_search_negative_path(self):        
        self.assertFalse(algorithms.search("date", self.array), "search function for negative path is not working")

if __name__ == "__main__":
    unittest.main()
