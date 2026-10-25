"""This module contains tests for the Python functions."""

import unittest

import sys

from pyfunctions import _python


class TestPythonFunctions(unittest.TestCase):
    """This class contains tests for the Python functions."""
    def setUp(self):
        self.settings = _python.Settings()

    def tearDown(self):
        del self.settings

    def test_absolute_path(self):
        self.assertEqual(
            self.settings.absolute_path,
            "false",
            "absolute_path getter is not working",
        )

    def test_bytecode_writing_boolean(self):
        self.assertEqual(
            sys.dont_write_bytecode, False, "bytecode writing is not working"
        )


if __name__ == "__main__":
    unittest.main()
