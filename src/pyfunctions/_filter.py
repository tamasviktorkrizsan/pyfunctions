#!/usr/bin/env python3
# part of python-ffmpeg Copyright (C) 2024 Tamas Viktor Krizsan
# <https://github.com/tamasviktorkrizsan>
# License: GPL-3.0-or-later

"""This module contains string filtering functions for filenames and paths."""

def filename(input_filename: str) -> str:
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
