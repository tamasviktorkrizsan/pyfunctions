#!/usr/bin/env python3
# part of python-ffmpeg Copyright (C) 2024 Tamas Viktor Krizsan
# <https://github.com/tamasviktorkrizsan>
# License: GPL-3.0-or-later

import json

import os


def word_combinator(user_settings_file="data.json"):

    json_file = open(
        os.path.join(os.path.dirname(__file__), user_settings_file)
    )

    word_object = json.load(json_file)

    word_list = word_object["list"]

    word_list_length=len(word_list)

    for prefix_index in range(0, word_list_length):

        for suffix_index in range(0, word_list_length):

            if prefix_index != suffix_index:

                print(word_list[prefix_index] + " " + word_list[suffix_index])