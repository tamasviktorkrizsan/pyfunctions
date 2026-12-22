"""This modules allows defining custom python behaviour."""

import sys
import os
import json

from pyfunctions import design_patterns


# TODO: modify this class, to extract settings from a env file


class Settings(metaclass=design_patterns.SingletonMeta):
    """This class storing environment settings for python-functions.

    Attributes:

    _absolute_path(bool): allow/disallow the creation of absolute paths
    (true/false).

    _production_byte_code_write(bool): allow or disallow the creation of pycache
    files, when not run through the unittest module (true/false).
    """

    def __init__(self, user_settings_file:str="python_user_settings.json"):
        json_file = open(
            os.path.join(os.path.dirname(__file__), user_settings_file),
            encoding="utf-8"
        )

        user_setting = json.load(json_file)

        self._absolute_path = user_setting["ABSOLUTE_PATH"]

        self._production_byte_code_write = user_setting[
            "PRODUCTION_BYTE_CODE_WRITE"
        ]

        self._default_keywords = user_setting["DEFAULT_KEYWORDS"]

        json_file.close()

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
