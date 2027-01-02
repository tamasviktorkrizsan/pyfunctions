"""This module contains tests for the object folder."""

import os, pathlib, unittest, pytest
from unittest.mock import Mock
from dotenv import load_dotenv
from pyfunctions import objects, algorithms

load_dotenv(dotenv_path=os.path.join(pathlib.Path.cwd(), "tests/.env"))

INPUT_TESTING_FOLDER_PATH = os.path.join(pathlib.Path.cwd(), os.getenv("INPUT_TESTING_PATH",""))

TEST_FILES = [
    "input test file 1.txt",
    "input test file 2.txt",
    "input test file 3.log",
    "input test file 4.log",
]


@pytest.mark.input
class TestMakeObjectList(unittest.TestCase):
    """This class contains tests for the make_object_list function."""

    def setUp(self):

        os.chdir(INPUT_TESTING_FOLDER_PATH)

    def test_pattern_list_2_object_list(self):
        mock = Mock(input_file=["*.txt", "*.log"])

        object_list = objects.make_object_list(mock)

        self.assertTrue(algorithms.search(object_list[0].input_file, TEST_FILES),"*.txt 1 doesnt work")

        self.assertTrue(algorithms.search(object_list[1].input_file, TEST_FILES),"*.txt 2 doesnt work")

        self.assertTrue(algorithms.search(object_list[2].input_file, TEST_FILES),"*.log 3 doesnt work")

        self.assertTrue(algorithms.search(object_list[3].input_file, TEST_FILES),"*.log 4 doesnt work")


    def test_pattern_2_object_list(self):
        mock = Mock(input_file="*.txt")

        object_list = objects.make_object_list(mock)

        self.assertTrue(algorithms.search(object_list[0].input_file, TEST_FILES),"*.txt 1 doesnt work")

        self.assertTrue(algorithms.search(object_list[1].input_file, TEST_FILES),"*.txt 2 doesnt work")


    def test_exact_file_2_object_list(self):
        mock = Mock(input_file="input test file 1.txt")

        object_list = objects.make_object_list(mock)

        self.assertEqual(
            object_list[0].input_file,
            "input test file 1.txt",
            "*.txt 1 doesnt work",
        )


if __name__ == "__main__":
    unittest.main()
