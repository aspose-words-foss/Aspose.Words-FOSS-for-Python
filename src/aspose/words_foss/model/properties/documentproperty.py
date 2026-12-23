from __future__ import annotations

import copy
import datetime

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import DateTimeFormatting
    from dotnet.globalization import NumberFormatting
    from aspose.words_foss.model.properties.propertytype import PropertyType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    DateTimeFormatting = _lazy_import(globals(), 'DateTimeFormatting', 'dotnet.globalization', 'DateTimeFormatting')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    PropertyType = _lazy_import(globals(), 'PropertyType', 'aspose.words_foss.model.properties.propertytype', 'PropertyType')


class DocumentProperty:
    MinUserPropId: int = 0x00000002

    def __init__(self, name: str, value: object) -> None:
        self.__value: object = None
        self.__link_target: str = ""
        self.__default_value_internal: object = None
        argumentutil.check_has_chars(name, "name")
        self.__name: str = name
        self.value = value

    def clone(self) -> DocumentProperty:
        # Memberwise copy is enough because all member variables are immutable.
        return copy.copy(self)

    @property
    def default_value_internal(self) -> object:
        return self.__default_value_internal

    @default_value_internal.setter
    def default_value_internal(self, value: object) -> None:
        self.__default_value_internal = value

    def from_bool(self, value: bool) -> None:
        self.value_internal = value

    def from_byte_array(self, data: list[int]) -> None:
        self.value_internal = data

    def from_date_time(self, value: datetime.datetime) -> None:
        self.value_internal = value

    def from_double(self, value: float) -> None:
        self.value_internal = value

    def from_int(self, value: int) -> None:
        self.value_internal = value

    def from_string(self, value: str) -> None:
        self.value_internal = value

    @staticmethod
    def get_default_value_for_property_type(propType: PropertyType) -> object:
        if propType == PropertyType.String:
            return ""
        elif propType == PropertyType.Number:
            return 0
        elif propType == PropertyType.Double:
            return 0.0
        elif propType == PropertyType.Boolean:
            return False
        elif propType == PropertyType.DateTime:
            return datetime.datetime.min
        elif propType == PropertyType.StringArray:
            return arrayutil.EmptyStringArray
        elif propType == PropertyType.ObjectArray:
            return arrayutil.EmptyObjectArray
        elif propType == PropertyType.ByteArray:
            return arrayutil.EmptyByteArray
        elif propType == PropertyType.Other:
            return None
        else:
            raise InvalidOperationException("Unknown property type.")

    @staticmethod
    def get_property_type_from_value(value: object) -> PropertyType:
        if isinstance(value, str):
            return PropertyType.String
        elif isinstance(value, bool):
            return PropertyType.Boolean
        elif isinstance(value, datetime.datetime):
            return PropertyType.DateTime
        elif isinstance(value, int):
            return PropertyType.Number
        elif isinstance(value, float):
            return PropertyType.Double
        elif isinstance(value, list):
            if value is arrayutil.EmptyStringArray:
                return PropertyType.StringArray
            if value is arrayutil.EmptyByteArray:
                return PropertyType.ByteArray
            if value is arrayutil.EmptyObjectArray:
                return PropertyType.ObjectArray
            if len(value) > 0 and all(isinstance(x, str) for x in value):
                return PropertyType.StringArray
            if len(value) > 0 and all(
                isinstance(x, int) and not isinstance(x, bool) and 0 <= x <= 255
                for x in value
            ):
                return PropertyType.ByteArray
            return PropertyType.ObjectArray
        elif isinstance(value, (bytes, bytearray)):
            return PropertyType.ByteArray
        else:
            return PropertyType.Other

    @property
    def is_link_to_content(self) -> bool:
        return stringutil.has_chars(self.__link_target)

    @property
    def link_source(self) -> str:
        return self.__link_target

    @property
    def link_target(self) -> str:
        return self.__link_target

    @link_target.setter
    def link_target(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.__link_target = value

    @property
    def name(self) -> str:
        return self.__name

    def to_bool(self) -> bool:
        return self.value_internal

    def to_byte_array(self) -> list[int]:
        return self.value_internal

    def to_date_time(self) -> datetime.datetime:
        return self.value_internal

    def to_double(self) -> float:
        return self.value_internal

    def to_int(self) -> int:
        return self.value_internal

    def to_string(self) -> str:
        kind = self.type_
        if kind == PropertyType.Boolean:
            # This is what MS Word returns;
            return "Y" if self.value_internal else "N"
        elif kind == PropertyType.DateTime:
            # Return only the date part since no time part is stored in a date time property.
            return DateTimeFormatting.format(self.value_internal, "d")
        elif kind == PropertyType.Double:
            # TestDocumentInformation.testJira12287Original()
            # .Net formats '1.0' as '1'. Let's Java does the same.
            return formatterpal.double_to_str(self.value_internal)
        else:
            # String, Number and the rest: the value's own ToString().
            value = self.value_internal
            if kind == PropertyType.String:
                return value
            if kind == PropertyType.Number:
                return NumberFormatting.int64(value)
            if kind == PropertyType.StringArray:
                return "System.String[]"
            if kind == PropertyType.ByteArray:
                return "System.Byte[]"
            if kind == PropertyType.ObjectArray:
                return "System.Object[]"
            return str(value)

    def __str__(self) -> str:
        return self.to_string()

    @property
    def type_(self) -> PropertyType:
        return self.get_property_type_from_value(self.value_internal)

    @property
    def value(self) -> object:
        value = self.value_internal

        # Characters below 0x09 are written by Word as their hex representation.
        if self.type_ == PropertyType.String:
            sb = StringBuilder()
            for ch in value:  # spare parenthesis for java autoporting
                # WORDSNET-12511 Word replaces characters below 0x09 with its HEX representation while displays it in UI.
                if ord(ch) <= 0x08:
                    sb.append_format("_x{0:X4}_", ord(ch))
                else:
                    sb.append(ch)

            value = sb.to_string()

        return value

    @value.setter
    def value(self, value: object) -> None:
        self.value_internal = value

    @property
    def value_internal(self) -> object:
        if self.__default_value_internal is None:
            return self.__value
        return self.__default_value_internal

    @value_internal.setter
    def value_internal(self, value: object) -> None:
        argumentutil.check_not_null(value, "value")

        if self.get_property_type_from_value(value) == PropertyType.Other:
            raise ArgumentException("The type of the value is not supported for a document property value.")

        self.__value = value
        self.__default_value_internal = None

    to_byte_array = _api.as_bytes(to_byte_array)
    type = type_
