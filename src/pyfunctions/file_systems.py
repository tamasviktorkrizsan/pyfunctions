#!/usr/bin/env python3
# part of python-functions Copyright (C) 2024 Tamas Viktor Krizsan
# <https://github.com/tamasviktorkrizsan>
# License: GPL-3.0-or-later

"""This module contains file and folder related operations, including naming,
search."""

import ntpath
import os
import pathlib


def convert_raw_string(input_string: str):
    """Convert a normal string to a raw string.

    Useful for handling dos style paths.     Arguments:

    input_string(str): A normal string.

    Returns:

    A raw string.
    """
    raw_folder_path = f"{input_string}"

    return raw_folder_path


def make_folder_name(output_folder_name: str):
    """Create an output folder name with path for output shell commands.

    Args:     output_folder_name(str): folder name string.

    Returns:     folder path in a raw string (for dos style paths).
    """
    folder_path = str(pathlib.Path.cwd().joinpath(output_folder_name))

    raw_folder_path = convert_raw_string(folder_path)

    return raw_folder_path


def make_filename(
    user_input_filename: str,
    user_output_filename_suffix: str | None = None,
    user_output_folder_name: str | None = None,
) -> str:
    """Create an output filename for output shell commands.

    Args:

    user_input_filename(str | None): filename string.

    user_output_filename_suffix(str | None): added ending to the filename with the
    file extension included.

    user_output_folder_name(str | None): optional. It will concat the filename with a
    folder or absolute path.

    Returns:     filename or full path in a raw string (for windows style
    paths).
    """
    filename_name = ntpath.basename(user_input_filename)
    filename_stem = ntpath.splitext(filename_name)[0]

    if user_output_filename_suffix is None:
        output_filename = filter_filename(filename_stem)

    else:
        output_filename = (
            filter_filename(filename_stem) + user_output_filename_suffix
        )

    if user_output_folder_name is None:
        return convert_raw_string(str(output_filename))

    else:
        output_path = convert_raw_string(
            ntpath.join(user_output_folder_name, output_filename)
        )

        return output_path


def scan_extension(user_input_filename: str) -> str:
    """Get the input file name's extension.

    Extract the input file's extension.

    Args:     user_input_filename(str): string.

    Returns:     file extension in the following format: ".extension"
    """
    filename = pathlib.Path(user_input_filename)

    extension = filename.suffix

    return extension


def reverse_path(input_path: str) -> str:
    """Reverse a given path.

    Invert a given path by stepping back its root folder replacing folder names
    with ('../'). For example: ('folder/subfolder') -> ('../../')

    Args:     input_path(str): a relative path.

    Returns:     inverted path string
    """
    # handle mixed style paths

    folder_depth = input_path.count("/") + input_path.count("\\")

    inverted_path = "../"

    for _ in range(folder_depth):
        inverted_path += "../"

    return inverted_path


def change_directory(input_path: str) -> any:
    """Change directory a given path.

    Invert a given path by stepping back its root folder replacing folder names
    with ('../'). For example: ('folder/subfolder') -> ('../../')

    Args:     input_path(str): a relative path.

    Returns:     inverted path string
    """
    absolute_path = os.path.join(pathlib.Path.cwd(), input_path)

    os.chdir(absolute_path)

    print("\ndirectory changed to " + absolute_path)


def filter_filename(input_filename: str) -> str:
    """Filter file or folder names with filesystem problematic characters.

    Replace filesystem problematic characters in filenames, to make it more
    OS/Shell/aesthetic friendly. Ordinary filenames will be returned untouched.
    The following characters will be replaced:

    Original character -> new character Whitespace(" ") -> Underscore("_")

    Args:     input_filename(str): filename string.

    Returns:     Corrected or untouched filename string.
    """
    # TODO: expand this function with more replace patterns

    return input_filename.replace(" ", "_")
