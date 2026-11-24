"""This module contains string related functions."""

#!/usr/bin/env python3
# part of python-functions Copyright (C) 2026 Tamas Viktor Krizsan
# <https://github.com/tamasviktorkrizsan>
# License: GPL-3.0-or-later


def word_combinator(word_list1: list, word_list2: list, conjunctive: str = " ") -> list:
    word_list_length1 = len(word_list1)
    word_list_length2 = len(word_list2)

    combined_words:list = []

    for prefix_index in range(0, word_list_length1):
        for suffix_index in range(0, word_list_length2):
            combined_words.append(
                word_list1[prefix_index]
                + conjunctive
                + word_list2[suffix_index]
            )

    return combined_words
