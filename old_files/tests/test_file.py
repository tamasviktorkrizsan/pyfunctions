#!/usr/bin/env python3

import unittest

import os

import pathlib

from old_files.src.pyfunctions import file
from old_files.src.pyfunctions import filter


TEST_FOLDER_PATH = os.path.join(pathlib.Path.cwd(), 'tests\\build')


class TestMakeFolderName(unittest.TestCase):

    def setUp(self):

        os.chdir(TEST_FOLDER_PATH)

    def test_make_folder_name(self):

        # Arrange & Act

        result = file.make_folder_name('OUTPUT')

        # Assert

        self.assertEqual(result, os.path.join(TEST_FOLDER_PATH, 'OUTPUT'), 'make_folder_name function is not working')


class TestMakeFilename(unittest.TestCase):

    def test_make_filename(self):

        # Arrange

        input_filename = 'D:\\files\\test file 1.mkv'

        output_format = '.264'

        # Act

        result = file.make_filename(input_filename, output_format)

        # Assert

        self.assertEqual(result, 'test_file_1.264', 'make_file_name function is not working')

    def test_make_filename_with_folder(self):

        # Arrange

        input_filename = 'D:\\files\\test file 1.mkv'

        output_format = '.264'

        # Act

        result = file.make_filename(input_filename, output_format, 'OUTPUT')

        # Assert

        self.assertEqual(result, 'OUTPUT\\test_file_1.264', 'make_file_name function is not working')


class TestScanExtension(unittest.TestCase):

    def setUp(self):

        # Arrange

        self.input_filename = 'test file 1.mkv'

    def test_scan_extension(self):

        # Act

        result = file.scan_extension(self.input_filename)

        # Assert

        self.assertEqual(result, '.mkv', 'scan_extension function is not working')


class TestSearchList(unittest.TestCase):

    def test_search_list(self):

        # Arrange

        input_filename = ["*.webm", "*.mp4", "*.mkv"]

        keyword = ".mkv"

        # Act

        result = file.search_list(input_filename, keyword)

        # Assert

        self.assertEqual(result, True, 'test_search_list function is not working')


class TestFilterFilename(unittest.TestCase):

    def test_filter_filename(self):

        # Arrange

        input_text = 'input test file 1.txt'

        # Act

        result = filter.filename(input_text)

        # Assert

        expected = 'input_test_file_1.txt'

        self.assertEqual(result, expected, 'scan_extension function is not working')


class TestReversePath(unittest.TestCase):

    def setUp(self):

        # Arrange

        self.input_filename = 'test file 1.mkv'

    def test_reverse_path(self):

        # Act

        result = file.reverse_path('Z_VERSION_CONTROL/CHECKSUM/')

        # Assert

        self.assertEqual(result, '../../../', 'reverse_path function is not working')


class TestChangeDirectory(unittest.TestCase):

    def setUp(self):
        os.chdir(TEST_FOLDER_PATH)

    def test_change_to_directory_1(self):

        # Act

        file.change_directory('output_test_folder_1')

        # Assert

        self.assertEqual(os.getcwd(), os.path.join(TEST_FOLDER_PATH, 'output_test_folder_1'),
                         'change directory function is not working')


if __name__ == '__main__':
    unittest.main()
