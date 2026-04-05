#!/usr/bin/env python3

import unittest

# import sys
# sys.path.insert(0, r'c:\Users\Tomi\github\python-functions\src')

import pyfunctions


class TestSingletonMeta(unittest.TestCase):

    def test_SingletonMeta(self):
        s1 = pyfunctions.design_patterns.SingletonMeta
        s2 = pyfunctions.design_patterns.SingletonMeta

        self.assertEqual(id(s1), id(s2), "Singleton class unit test failed, variables containing different instances.")


if __name__ == '__main__':
    unittest.main()
