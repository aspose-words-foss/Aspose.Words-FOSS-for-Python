from __future__ import annotations

import datetime
from typing import overload

from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.tables.preferredwidthtype import PreferredWidthType
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.styles import styleconvertutil
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.fields.expressions.constants.booleanconstant import BooleanConstant
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nrx.nrxunit import NrxUnit
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    BooleanConstant = _lazy_import(globals(), 'BooleanConstant', 'aspose.words_foss.model.fields.expressions.constants.booleanconstant', 'BooleanConstant')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NrxUnit = _lazy_import(globals(), 'NrxUnit', 'aspose.words_foss.model.nrx.nrxunit', 'NrxUnit')


class NrxXmlBuilder_partial_part_1:
    @staticmethod
    def dont_write_off(value: bool) -> object:
        if value:
            return value
        return None

    @staticmethod
    def get_prefix(name: str) -> str:
        separator_pos = name.find(":")
        if separator_pos > 0:
            return name[: separator_pos + 1]
        return ""

    @staticmethod
    def percent_to_xml(value: float) -> str:
        return formatterpal.double_to_str_n_decimals(value, 3) + "%"

    @staticmethod
    def to_universal_measure(value: float, sourceUnit: NrxUnit, targetUnit: NrxUnit) -> str:
        from aspose.words_foss.model.nrx import nrxxmlutil

        units = NrxXmlBuilder_partial_part_1.unit_to_string(targetUnit)
        target_value = nrxxmlutil.convert_measure(value, sourceUnit, targetUnit)
        return formatterpal.double_to_str_9_decimals(target_value) + units

    @staticmethod
    def unit_to_string(unit: NrxUnit) -> str:
        if unit == NrxUnit.Millimeter:
            return "mm"
        if unit == NrxUnit.Centimeter:
            return "cm"
        if unit == NrxUnit.Inch:
            return "in"
        if unit == NrxUnit.Point:
            return "pt"
        if unit == NrxUnit.Pica:
            return "pc"
        # ISO 29500 does not define other units for universal measure, so throw
        raise InvalidOperationException("Unknown universal measure.")

    @overload
    def write_attribute(self, attributeName: str, value: object, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: object, defaultValue: object, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: str, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: DrColor, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: int, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: list[int], /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: float, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: datetime.datetime, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: datetime.datetime, targetKind: int, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: bool, /) -> None: ...
    def write_attribute(self, attributeName: str, value: object | str | DrColor | int | list[int] | float | datetime.datetime | bool, defaultValue: object | int = ..., /) -> None:
        if value is None and defaultValue is not ...:
            value = defaultValue
        # Do not write element if the value not set.
        if value is None:
            return
        if isinstance(value, BooleanConstant):
            value = value.value_boolean
        if isinstance(value, bool):
            if self._NrxXmlBuilder__use_on_off:
                self.write_attribute_string(attributeName, "on" if value else "off")
            else:
                self.write_attribute_string(attributeName, "true" if value else "false")
        elif isinstance(value, str):
            if stringutil.has_chars(value):
                self.write_attribute_string(attributeName, value)
        elif isinstance(value, DrColor):
            from aspose.words_foss.model.nrx import nrxxmlutil

            self.write_attribute(attributeName, nrxxmlutil.color_to_xml(value))
        elif isinstance(value, int):
            self.write_attribute_string(attributeName, formatterpal.int_to_xml(value))
        elif isinstance(value, float):
            self.write_attribute_string(attributeName, formatterpal.double_to_str_2_decimals(value))
        elif isinstance(value, list):
            from aspose.words_foss.model.nrx import nrxxmlutil

            self.write_attribute_string(attributeName, nrxxmlutil.bytes_to_base_64_attribute(value))
        elif isinstance(value, datetime.datetime):
            # Only local time, an aware value or DateTimeKind.Local (2), is converted to UTC; a naive value is written
            # as is, as C# writes Unspecified and Utc.
            if defaultValue == 2 or defaultValue is ... and value.tzinfo is not None:
                value = value.astimezone(datetime.timezone.utc)
            value = value.replace(tzinfo=None)
            self.write_attribute(attributeName, formatterpal.date_time_to_xml_utc(value))
        else:
            raise InvalidOperationException("Unknown object type in WriteAttribute method.")

    def write_attribute_if_not_default(self, attributeName: str, value: str, defaultValue: str) -> None:
        if value != defaultValue:
            self.write_attribute(attributeName, value)

    @overload
    def write_attribute_if_not_zero(self, attributeName: str, value: float, /) -> None: ...
    @overload
    def write_attribute_if_not_zero(self, attributeName: str, value: int, /) -> None: ...
    def write_attribute_if_not_zero(self, attributeName: str, value: float | int, /) -> None:
        if isinstance(value, float):
            if not mathutil.is_zero(value):
                self.write_attribute(attributeName, value)
        elif value != 0:
            self.write_attribute(attributeName, value)

    def write_attribute_if_true(self, attributeName: str, value: bool) -> None:
        if value:
            self.write_attribute_string(attributeName, "on" if self._NrxXmlBuilder__use_on_off else "true")

    @overload
    def write_attribute_u_int(self, attributeName: str, value: object, /) -> None: ...
    @overload
    def write_attribute_u_int(self, attributeName: str, value: object, defaultValue: object, /) -> None: ...
    @overload
    def write_attribute_u_int(self, attributeName: str, value: int, /) -> None: ...
    def write_attribute_u_int(self, attributeName: str, value: object | int, defaultValue: object = ..., /) -> None:
        # Do not write element if the value not set.
        if value is None and defaultValue is not ...:
            value = defaultValue
        if value is None:
            return
        self.write_attribute_string(attributeName, formatterpal.u_int_to_xml(value))

    def write_bool_val_explicit(self, elementName: str, value: bool) -> None:
        self.write_val(elementName, "on" if value else "off")

    def write_border(self, elementName: str, border: Border) -> None:
        if border is None or border.is_inherited:
            return

        # WORDSNET-11214 MS Word writes 'DistanceFromText' even when LineStyle is 'None'.
        if border.is_nil:
            self.write_element_with_attributes(elementName, "w:val", "nil")
        else:
            self.write_border_core(elementName, border)

    def write_border_core(self, elementName: str, border: Border) -> None:
        # Do nothing by default.
        pass

    def write_borders(self, elementName: str, *borderNameValuePairs: object) -> None:
        length = len(borderNameValuePairs) // 2

        # check if non-empty attribute values present
        element_has_borders = False

        for i in range(length):
            border = borderNameValuePairs[i * 2 + 1]

            if border is not None and not border.is_inherited:
                element_has_borders = True
                break

        # return if no non-empty attributes found
        if not element_has_borders:
            return

        self.start_element(elementName)

        for i in range(length):
            self.write_border(borderNameValuePairs[i * 2], borderNameValuePairs[i * 2 + 1])

        self.end_element()

    def write_element_with_attributes(self, elementName: str, *attrNamesValues: object) -> None:
        if self.write_element_with_attributes_start(elementName, *attrNamesValues):
            self.end_element()

    def write_element_with_attributes_start(self, elementName: str, *attrNamesValues: object) -> bool:
        length = len(attrNamesValues) // 2

        # check if non-empty attribute values present
        element_has_attributes = False

        for i in range(length):
            attr_value = attrNamesValues[i * 2 + 1]
            if attr_value is not None:
                if not (isinstance(attr_value, str) and attr_value == ""):
                    element_has_attributes = True
                    break

        # return if no non-empty attributes found
        if not element_has_attributes:
            return False

        self.start_element(elementName)
        for i in range(length):
            attr_name = attrNamesValues[i * 2]
            attr_value = attrNamesValues[i * 2 + 1]
            self.write_attribute(attr_name, attr_value)

        return True

    @overload
    def write_length(self, elementName: str, lengthInTwips: int, isIsoStrict: bool, /) -> None: ...
    @overload
    def write_length(self, elementName: str, value: int, type: PreferredWidthType, isIsoStrict: bool, /) -> None: ...
    @overload
    def write_length(self, elementName: str, length: PreferredWidth, isIsoStrict: bool, /) -> None: ...
    def write_length(self, elementName: str, lengthInTwips: int | PreferredWidth, isIsoStrict: bool | PreferredWidthType, isIsoStrict_4: bool = ..., /) -> None:
        # Do not write this element if the value is not set.
        if lengthInTwips is None:
            return

        if isIsoStrict_4 is ...:
            if isinstance(lengthInTwips, PreferredWidth):
                value = lengthInTwips.value_raw
                type_ = lengthInTwips.type_
                is_iso_strict = isIsoStrict
            else:
                value = lengthInTwips
                type_ = PreferredWidthType.Points
                is_iso_strict = isIsoStrict
        else:
            value = lengthInTwips
            type_ = isIsoStrict
            is_iso_strict = isIsoStrict_4

        if is_iso_strict:
            if type_ == PreferredWidthType.Percent:
                str_value = self.percent_to_xml(float(value) / PreferredWidth.PercentFactor)
            else:
                str_value = self.to_universal_measure(value, NrxUnit.Twips, NrxUnit.Point)
        else:
            str_value = formatterpal.int_to_xml(value)

        self.write_element_with_attributes(
            elementName,
            "w:w", str_value,
            "w:type", styleconvertutil.length_type_to_xml(type_))

    def write_margins(self, elementName: str, marginTop: PreferredWidth, marginLeft: PreferredWidth, marginBottom: PreferredWidth, marginRight: PreferredWidth, isDocxIsoStrict: bool) -> None:
        if (marginTop is not None) or (marginLeft is not None) or (marginBottom is not None) or (marginRight is not None):
            self.start_element(elementName)
            self.write_length("w:top", marginTop, isDocxIsoStrict)
            self.write_length("w:start" if isDocxIsoStrict else "w:left", marginLeft, isDocxIsoStrict)
            self.write_length("w:bottom", marginBottom, isDocxIsoStrict)
            self.write_length("w:end" if isDocxIsoStrict else "w:right", marginRight, isDocxIsoStrict)
            self.end_element()  # w:tcMar

    @overload
    def write_set(self, attributeName: str, x: str, y: str, /) -> None: ...
    @overload
    def write_set(self, attributeName: str, x: str, y: str, z: str, /) -> None: ...
    def write_set(self, attributeName: str, x: str, y: str, z: str = ..., /) -> None:
        values = [x, y] if z is ... else [x, y, z]
        text = ",".join("" if v is None else v for v in values)
        self.write_attribute(attributeName, text.rstrip(","))

    def write_shd(self, shading: Shading) -> None:
        # Do nothing by default.
        pass

    @overload
    def write_val(self, elementName: str, value: object, /) -> None: ...
    @overload
    def write_val(self, elementName: str, value: str, /) -> None: ...
    @overload
    def write_val(self, elementName: str, value: DrColor, /) -> None: ...
    @overload
    def write_val(self, elementName: str, value: int, /) -> None: ...
    @overload
    def write_val(self, elementName: str, value: list[int], /) -> None: ...
    @overload
    def write_val(self, elementName: str, value: bool, /) -> None: ...
    def write_val(self, elementName: str, value: object | str | DrColor | int | list[int] | bool, /) -> None:
        # Do not write element if the value not set.
        if value is None:
            return

        if isinstance(value, bool):
            if value:
                self.write_empty_element(elementName)  # do not write "on", "on" is default
            else:
                self.write_val(elementName, "off")
        elif isinstance(value, str):
            if stringutil.has_chars(value):
                self.start_element(elementName)
                self.write_attribute_string(self.get_prefix(elementName) + "val", value)
                self.end_element()
        elif isinstance(value, int):
            self.write_val(elementName, formatterpal.int_to_xml(value))
        elif isinstance(value, DrColor):
            from aspose.words_foss.model.nrx import nrxxmlutil

            self.write_val(elementName, nrxxmlutil.color_to_xml(value))
        elif isinstance(value, list):
            from aspose.words_foss.model.nrx import nrxxmlutil

            if len(value) > 0:
                self.write_val(elementName, nrxxmlutil.bytes_to_base_64_attribute(value))
        else:
            raise InvalidOperationException("Unknown object type in the WriteVal method.")

    def write_val_even_if_empty(self, elementName: str, value: str) -> None:
        if value is not None:
            self.start_element(elementName)
            self.write_attribute_string(self.get_prefix(elementName) + "val", value)
            self.end_element()

    def write_val_if_not_default(self, elementName: str, value: int, defaultValue: int) -> None:
        if value != defaultValue:
            self.write_val(elementName, value)

    def write_val_if_positive(self, elementName: str, value: int) -> None:
        if value > 0:
            self.write_val(elementName, formatterpal.int_to_xml(value))

    def write_val_if_true(self, elementName: str, value: bool) -> None:
        if value:
            self.write_empty_element(elementName)  # do not write "on", "on" is default

    def write_val_required(self, elementName: str, value: str) -> None:
        if not stringutil.has_chars(value):
            raise InvalidOperationException("Attempted to write a null or empty value, but it is required according to the schema.")

        self.write_val(elementName, value)