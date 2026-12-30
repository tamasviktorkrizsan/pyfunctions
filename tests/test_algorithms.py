"""This module contains tests for the algorithms module."""

import unittest

from pyfunctions import algorithms


class TestSearch(unittest.TestCase):
    def setUp(self):
        self.array = ["*.MP4", "*.webm", "*.mkv"]   
    
    def test_search_positive_path(self):        
        self.assertTrue(algorithms.search("*.mp4", self.array,), "search function for positive path is not working")
       
    def test_search_negative_path(self):        
        self.assertFalse(algorithms.search("*.mp3", self.array), "search function for negative path is not working")

if __name__ == "__main__":
    unittest.main()
