from __future__ import annotations
import copy
from functools import cache


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.globalization import _data
    from dotnet.globalization import _errors
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    _data = _lazy_import(globals(), '_data', 'dotnet.globalization', '_data')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')

TURKISH_LANGUAGES = ("tr", "az")
TURKISH = "tr-TR"


@cache
def _tables(kind):
    maps = _data.casing()["maps"][kind]
    return ({int(k): chr(v) for k, v in maps["upper"].items()}, {int(k): chr(v) for k, v in maps["lower"].items()})


def _kind(name):
    casing = _data.casing()
    if name in casing["kinds"]:
        return casing["kinds"][name]
    language = name.split("-", 1)[0].split("_", 1)[0].lower()
    return TURKISH if language in TURKISH_LANGUAGES else casing["default"]


class TextInfo:

    def __init__(self, row, culture_name, read_only=False):
        self._row = row
        self._culture_name = culture_name
        self._list_separator = None
        self._is_read_only = read_only
        self._upper, self._lower = _tables(_kind(row["cultureName"]))

    @property
    def ansi_code_page(self):
        return self._row["ansiCodePage"]

    @property
    def oem_code_page(self):
        return self._row["oemCodePage"]

    @property
    def mac_code_page(self):
        return self._row["macCodePage"]

    @property
    def ebcdic_code_page(self):
        return self._row["ebcdicCodePage"]

    @property
    def LCID(self):
        return self._row["lcid"]

    @property
    def culture_name(self):
        return self._row["cultureName"]

    @property
    def is_read_only(self):
        return self._is_read_only

    @property
    def is_right_to_left(self):
        return self._row["isRightToLeft"]

    def clone(self):
        o = copy.copy(self)
        o._is_read_only = False
        return o

    @staticmethod
    def read_only(textInfo):
        if textInfo is None:
            raise ArgumentNullException("textInfo")
        if textInfo.is_read_only:
            return textInfo
        o = copy.copy(textInfo)
        o._is_read_only = True
        return o

    def _verify_writable(self):
        if self._is_read_only:
            raise _errors.read_only()

    @property
    def list_separator(self):
        if self._list_separator is None:
            self._list_separator = self._row["listSeparator"]
        return self._list_separator

    @list_separator.setter
    def list_separator(self, value):
        if value is None:
            raise ArgumentNullException("value")
        self._verify_writable()
        self._list_separator = value

    def to_lower(self, str):
        if str is None:
            raise ArgumentNullException("str")
        return str.translate(self._lower)

    def to_upper(self, str):
        if str is None:
            raise ArgumentNullException("str")
        return str.translate(self._upper)

    def equals(self, obj):
        return isinstance(obj, TextInfo) and self.culture_name == obj.culture_name

    def get_hash_code(self):
        return hash(self.culture_name)

    def to_string(self):
        return "TextInfo - " + self._culture_name

    def __eq__(self, other):
        return self.equals(other)

    def __hash__(self):
        return self.get_hash_code()

    def __str__(self):
        return self.to_string()
