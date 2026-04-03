import unittest

import filter


class TestParameterFilter(unittest.TestCase):
    def test_default(self):

        input_parameter = "default"

        expected = True

        result = filter.filter_parameter(input_parameter)

        self.assertEqual(expected, result)

    def test_auto(self):

        input_parameter = "auto"

        expected = True

        result = filter.filter_parameter(input_parameter)

        self.assertEqual(expected, result)

    def test_empty(self):

        input_parameter = ""

        expected = True

        result = filter.filter_parameter(input_parameter)

        self.assertEqual(expected, result)

    def test_empty_with_one_space(self):
        input_parameter = " "

        expected = True

        result = filter.filter_parameter(input_parameter)

        self.assertEqual(expected, result)

    def test_false(self):

        input_parameter = " other"

        expected = False

        result = filter.filter_parameter(input_parameter)

        self.assertEqual(expected, result)


if __name__ == '__main__':
    unittest.main()
