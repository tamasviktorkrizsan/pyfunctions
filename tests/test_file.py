"""This module contains tests for the file operations."""

import unittest

import os

import pathlib
import tempfile

from pyfunctions import file_system


class TestMakeFolderName(unittest.TestCase):
    """This class contains tests for the make_folder_name function."""

    def setUp(self):
        self.original_directory = pathlib.Path.cwd()
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.test_folder_path = pathlib.Path(self.temporary_directory.name)
        os.chdir(self.test_folder_path)

    def tearDown(self):
        os.chdir(self.original_directory)
        self.temporary_directory.cleanup()

    def test_make_folder_name(self):
        # Arrange & Act

        result = file_system.make_folder_name("OUTPUT")

        # Assert

        self.assertEqual(
            result,
            os.path.join(self.test_folder_path, "OUTPUT"),
            "make_folder_name function is not working",
        )


class TestMakeFilename(unittest.TestCase):
    """This class contains tests for the make_filename function."""

    def test_make_filename(self):
        # Arrange

        input_filename = "D:\\files\\test file 1.mkv"

        output_format = ".264"

        # Act

        result = file_system.make_filename(input_filename, output_format)

        # Assert

        self.assertEqual(
            result, "test_file_1.264", "make_file_name function is not working"
        )

    def test_make_filename_with_folder(self):
        # Arrange

        input_filename = "D:\\files\\test file 1.mkv"

        output_format = ".264"

        # Act

        result = file_system.make_filename(
            input_filename, output_format, "OUTPUT"
        )

        # Assert

        self.assertEqual(
            result,
            "OUTPUT\\test_file_1.264",
            "make_file_name function is not working",
        )


class TestScanExtension(unittest.TestCase):
    """This class contains tests for the scan_extension function."""

    def setUp(self):
        # Arrange

        self.input_filename = "test file 1.mkv"

    def test_scan_extension(self):
        # Act

        result = file_system.scan_extension(self.input_filename)

        # Assert

        self.assertEqual(
            result, ".mkv", "scan_extension function is not working"
        )


class TestSearchList(unittest.TestCase):
    """This class contains tests for the search_list function."""

    def test_search_list(self):
        # Arrange

        input_filename = ["*.webm", "*.mp4", "*.mkv"]

        keyword = ".mkv"

        # Act

        result = file_system.find_pattern(input_filename, keyword)

        # Assert

        self.assertEqual(
            result, True, "test_search_list function is not working"
        )


class TestFilterFilename(unittest.TestCase):
    """This class contains tests for the filter_filename function."""

    def test_filter_filename(self):
        # Arrange

        input_text = "input test file 1.txt"

        # Act

        result = file_system.filter_filename(input_text)

        # Assert

        expected = "input_test_file_1.txt"

        self.assertEqual(
            result, expected, "filter_filename function is not working"
        )


class TestReversePath(unittest.TestCase):
    """This class contains tests for the reverse_path function."""

    def setUp(self):
        # Arrange

        self.input_filename = "test file 1.mkv"

    def test_reverse_path(self):
        # Act

        result = file_system.reverse_path("Z_VERSION_CONTROL/CHECKSUM/")

        # Assert

        self.assertEqual(
            result, "../../../", "reverse_path function is not working"
        )


class TestChangeDirectory(unittest.TestCase):
    """This class contains tests for the change_directory function."""

    def setUp(self):
        self.original_directory = pathlib.Path.cwd()
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.test_folder_path = pathlib.Path(self.temporary_directory.name)
        (self.test_folder_path / "output_test_folder_1").mkdir()
        os.chdir(self.test_folder_path)

    def tearDown(self):
        os.chdir(self.original_directory)
        self.temporary_directory.cleanup()

    def test_change_to_directory_1(self):
        # Act

        file_system.change_directory("output_test_folder_1")

        # Assert

        self.assertEqual(
            os.getcwd(),
            os.path.join(self.test_folder_path, "output_test_folder_1"),
            "change directory function is not working",
        )


if __name__ == "__main__":
    unittest.main()
