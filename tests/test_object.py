"""This module contains tests for the object folder."""

import os
import unittest
from unittest.mock import Mock
import pathlib
import tempfile
from pyfunctions import objects, algorithms


class TestMakeObjectList(unittest.TestCase):
    """This class contains tests for the make_object_list function."""

    def setUp(self):
        self.original_directory = pathlib.Path.cwd()
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.test_folder_path = pathlib.Path(self.temporary_directory.name)
        os.chdir(self.test_folder_path)
        
        self.test_files_list: list = [ 
            "input_test_file_1.txt",
            "input_test_file_2.txt",
            "input_test_file_3.log",
            "input_test_file_4.log"
        ]

        for filename in self.test_files_list:
            (self.test_folder_path / filename).touch()

    def tearDown(self):
        os.chdir(self.original_directory)
        self.temporary_directory.cleanup()

    def test_pattern_list_2_object_list(self):
        mock = Mock(input_file=["*.txt", "*.log"])

        object_list = objects.make_object_list(mock)

        self.assertTrue(
            algorithms.search(object_list[0].input_file, self.test_files_list),
            "*.txt 1 doesnt work",
        )

        self.assertTrue(
            algorithms.search(object_list[1].input_file, self.test_files_list),
            "*.txt 2 doesnt work",
        )

        self.assertTrue(
            algorithms.search(object_list[2].input_file, self.test_files_list),
            "*.log 3 doesnt work",
        )

        self.assertTrue(
            algorithms.search(object_list[3].input_file, self.test_files_list),
            "*.log 4 doesnt work",
        )


    def test_pattern_2_object_list(self):
        mock = Mock(input_file="*.txt")

        object_list = objects.make_object_list(mock)

        self.assertTrue(
            algorithms.search(object_list[0].input_file, self.test_files_list),"*.txt 1 doesnt work")
        
        self.assertTrue(
            algorithms.search(object_list[1].input_file, self.test_files_list),"*.txt 2 doesnt work",)

    def test_exact_file_2_object_list(self):
        mock = Mock(input_file="input_test_file_1.txt")

        object_list = objects.make_object_list(mock)

        self.assertEqual(
            object_list[0].input_file,
            "input_test_file_1.txt",
            "*.txt 1 doesnt work",
        )


if __name__ == "__main__":
    unittest.main()
