"""This module contains tests for the design patterns."""

import unittest

from pyfunctions import _design_patterns


class TestSingletonMeta(unittest.TestCase):
    def test_SingletonMeta(self):
        s1 = _design_patterns.SingletonMeta
        s2 = _design_patterns.SingletonMeta

        self.assertEqual(
            id(s1),
            id(s2),
            "Singleton class unit test failed, variables containing "
            "different instances.",
        )


if __name__ == "__main__":
    unittest.main()
