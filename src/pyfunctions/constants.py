#!/usr/bin/env python3
# part of python-functions Copyright (C) 2024 Tamas Viktor Krizsan
# <https://github.com/tamasviktorkrizsan>
# License: GPL-3.0-or-later

"""This module contains constants used in the python-functions package."""


_DEFAULT_KEYWORDS = '["", " ", "auto", "default"]'

@property
def DEFAULT_KEYWORDS() -> list[str]:
    return _DEFAULT_KEYWORDS

