"""This module contains tests for the file operations."""

import os, pathlib, unittest, pytest
from dotenv import load_dotenv
from pyfunctions import file_systems

load_dotenv(dotenv_path=os.path.join(pathlib.Path.cwd(), "tests/.env"))

INPUT_TESTING_FOLDER_PATH = os.path.join(pathlib.Path.cwd(), os.getenv("INPUT_TESTING_PATH"))

OUTPUT_TESTING_FOLDER_PATH = os.path.join(pathlib.Path.cwd(), os.getenv("OUTPUT_TESTING_PATH"))


@pytest.mark.output
class TestMakeFolderName(unittest.TestCase):
    """This class contains tests for the make_folder_name function."""

    def setUp(self):
        os.chdir(OUTPUT_TESTING_FOLDER_PATH)

    def test_make_folder_name(self):

        result = file_systems.make_folder_name("OUTPUT TEST FOLDER 1")

        self.assertEqual(
            result,
            os.path.join(OUTPUT_TESTING_FOLDER_PATH, "OUTPUT TEST FOLDER 1"),
            "make_folder_name function is not working",
        )


@pytest.mark.output
class TestMakeFilename(unittest.TestCase):
    """This class contains tests for the make_filename function."""

    def test_make_filename(self):
        
        input_filename = "D:\\files\\test file 1.mkv"

        output_format = ".264"

        result = file_systems.make_filename(input_filename, output_format)

        self.assertEqual(
            result, "test_file_1.264", "make_file_name function is not working"
        )

    def test_make_filename_with_folder(self):

        input_filename = "D:\\files\\test file 1.mkv"

        output_format = ".264"

        result = file_systems.make_filename(
            input_filename, output_format, "OUTPUT TEST FOLDER 1"
        )

        self.assertEqual(
            result,
            "OUTPUT TEST FOLDER 1\\test_file_1.264",
            "make_file_name function is not working",
        )


@pytest.mark.input
class TestScanExtension(unittest.TestCase):
    """This class contains tests for the scan_extension function."""

    def setUp(self):

        self.input_filename = "test file 1.mkv"

    def test_scan_extension(self):

        result = file_systems.scan_extension(self.input_filename)

        self.assertEqual(
            result, ".mkv", "scan_extension function is not working"
        )


@pytest.mark.output
class TestFilterFilename(unittest.TestCase):
    """This class contains tests for the filter_filename function."""

    def test_filter_filename(self):

        input_text = "input test file 1.txt"

        result = file_systems.filter_filename(input_text)

        expected = "input_test_file_1.txt"

        self.assertEqual(
            result, expected, "filter_filename function is not working"
        )


@pytest.mark.input
class TestReversePath(unittest.TestCase):
    """This class contains tests for the reverse_path function."""

    def setUp(self):

        self.input_filename = "test file 1.mkv"

    def test_reverse_path(self):

        result = file_systems.reverse_path("Z_VERSION_CONTROL/CHECKSUM/")

        self.assertEqual(
            result, "../../../", "reverse_path function is not working"
        )


@pytest.mark.input
class TestChangeDirectory(unittest.TestCase):
    """This class contains tests for the change_directory function."""

    def setUp(self):
        os.chdir(INPUT_TESTING_FOLDER_PATH)

    def test_change_to_directory_1(self):

        file_systems.change_directory("input test folder 1")

        self.assertEqual(
            os.getcwd(),
            os.path.join(INPUT_TESTING_FOLDER_PATH, "input test folder 1"),
            "change directory function is not working",
        )


if __name__ == "__main__":
    unittest.main()
