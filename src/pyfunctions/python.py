#!/usr/bin/env python3
# part of python-functions Copyright (C) 2024 Tamas Viktor Krizsan
# <https://github.com/tamasviktorkrizsan>
# License: GPL-3.0-or-later

"""This modules allows defining custom python behaviour."""

import sys
import os
from dotenv import load_dotenv
from pyfunctions import design_patterns, constants

load_dotenv()


class Settings(metaclass=design_patterns.SingletonMeta):
    """This class storing environment settings for python-functions.

    Attributes:

    _absolute_path(bool): allow/disallow the creation of absolute paths
    (true/false).

    _production_byte_code_write(bool): allow or disallow the creation of pycache
    files, when not run through the unittest module (true/false).
    """

    def __init__(self):

        self._absolute_path = os.getenv("ABSOLUTE_PATH")

        self._production_byte_code_write = os.getenv(
            "PRODUCTION_BYTE_CODE_WRITE"
        )

        self._default_keywords = constants.DEFAULT_KEYWORDS

        if (
            "unittest" not in sys.modules
            and self._production_byte_code_write == "false"
        ):
            sys.dont_write_bytecode = True

    @property
    def absolute_path(self) -> bool:
        return self._absolute_path

    @property
    def default_keywords(self) -> list[str]:
        return self._default_keywords
