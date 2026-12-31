#!/usr/bin/env python3
# part of python-functions Copyright (C) 2024 Tamas Viktor Krizsan
# <https://github.com/tamasviktorkrizsan>
# License: GPL-3.0-or-later
# Sources: https://youtube.com/playlist?list=PLyriihBWoulw06D-xIpt-OX_MGmU1nI25&si=9RjWMA2TCEmhTS4t

"""This module contains common algorithm types."""


def search(pattern: str, array: list) -> bool:
    """Case-insensitive search for a pattern in a list.

    Args:
        pattern: The pattern to search for.
        array: The list to search in.
        
    Returns:
        True if the pattern is found, False otherwise.
    """

    filtered_pattern: str = pattern.lower()
    
    filtered_array: list = [item.lower() for item in array]

    i: int = 0
    array_length: int = len(array)

    while i < array_length and filtered_array[i] != filtered_pattern:
        i += 1
                
    if i < array_length:
        return True

    else:
        return False