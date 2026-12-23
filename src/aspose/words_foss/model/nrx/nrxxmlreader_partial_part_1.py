from __future__ import annotations
import math
import re
from typing import overload

from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.tables.preferredwidthtype import PreferredWidthType
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.styles import styleconvertutil
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_nodes
from aspose.words_foss import _fast_props
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import stackextension
    from aspose.foundation.common import formatterpal
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.formfields.formfieldpr import FormFieldPr
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.nrx.nrxunit import NrxUnit
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.document import warningstrings
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    NrxUnit = _lazy_import(globals(), 'NrxUnit', 'aspose.words_foss.model.nrx.nrxunit', 'NrxUnit')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')


class NrxXmlReader_partial_part_1:
    @overload
    @staticmethod
    def convert_universal_measure(value: str, targetUnit: NrxUnit, complianceInfo: OoxmlComplianceInfo, /) -> float: ...
    @overload
    @staticmethod
    def convert_universal_measure(p: str, nrxUnit: NrxUnit, /) -> float: ...
    @staticmethod
    def convert_universal_measure(value: str, targetUnit: NrxUnit, complianceInfo: OoxmlComplianceInfo = ..., /) -> float:
        if complianceInfo is ...:
            complianceInfo = None
        result = NrxXmlReader_partial_part_1.try_convert_universal_measure(value, targetUnit, complianceInfo)
        return 0.0 if math.isnan(result) else result

    @property
    def current_form_field_pr(self) -> FormFieldPr:
        return stackextension.top(self._NrxXmlReader__form_field_pr_stack)

    def get_value_as_100_ths_of_point(self, complianceInfo: OoxmlComplianceInfo) -> int:
        return mathutil.double_to_int(
            self.convert_universal_measure(self.value, NrxUnit.HundredthsOfPoint, complianceInfo))

    def get_value_as_emus(self, complianceInfo: OoxmlComplianceInfo) -> float:
        return self.convert_universal_measure(self.value, NrxUnit.Emus, complianceInfo)

    def get_value_as_twips(self, complianceInfo: OoxmlComplianceInfo) -> int:
        return mathutil.double_to_int(
            self.convert_universal_measure(self.value, NrxUnit.Twips, complianceInfo))

    def get_value_as_twips_as_short(self, complianceInfo: OoxmlComplianceInfo) -> int:
        return mathutil.double_to_short(
            self.convert_universal_measure(self.value, NrxUnit.Twips, complianceInfo))

    @staticmethod
    def is_percentage(val: str) -> bool:
        return len(val) >= 1 and val[-1] == "%"

    @staticmethod
    def is_universal_measure(value: str) -> bool:
        if not stringutil.has_chars(value) or stringutil.is_digit(ord(value[-1])):
            return False
        from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
        if NrxXmlReader._NrxXmlReader__universal_measure_regex is None:
            NrxXmlReader._NrxXmlReader__universal_measure_regex = re.compile(
                r"-?[0-9]+(\.[0-9]+)?(mm|cm|in|pt|pc|pi)")
        return NrxXmlReader._NrxXmlReader__universal_measure_regex.search(value) is not None

    @property
    def is_word_namespace(self) -> bool:
        raise InvalidOperationException("Abstract implementation is called.")

    def pop_form_field_pr(self) -> None:
        stack = self._NrxXmlReader__form_field_pr_stack
        if len(stack) == 0:
            raise InvalidOperationException("Stack empty.")
        stack.pop()

    def push_form_field_pr(self, value: FormFieldPr) -> None:
        self._NrxXmlReader__form_field_pr_stack.append(value)

    def read_attribute_as_emus(self, localName: str, defaultValue: float,
                               complianceInfo: OoxmlComplianceInfo) -> float:
        str_value = self.read_attribute(localName, None)
        result = self.try_convert_universal_measure_to_emus(str_value, complianceInfo)
        return defaultValue if math.isnan(result) else result

    def read_bool_ex_val(self) -> AttrBoolEx:
        if _fast_paths.ENABLED:
            value = _fast_nodes.read_bool_ex_val(self)
            if value is not _fast_paths.DECLINED:
                return value
        return self._read_bool_ex_val_port()

    def _read_bool_ex_val_port(self) -> AttrBoolEx:
        val = self.read_val()
        if stringutil.has_chars(val):
            return AttrBoolEx.from_bool(self.xml_to_bool(val))
        else:
            return AttrBoolEx.True_

    def read_bool_val(self) -> bool:
        if _fast_paths.ENABLED:
            value = _fast_nodes.read_bool_val(self)
            if value is not _fast_paths.DECLINED:
                return value
        return self._read_bool_val_port()

    def _read_bool_val_port(self) -> bool:
        val = self.read_val()
        if stringutil.has_chars(val):
            return self.xml_to_bool(val)
        else:
            return True

    def read_border(self) -> Border:
        if _fast_paths.ENABLED:
            border = _fast_nodes.read_border(self)
            if border is not None:
                return border
        return self._read_border_port()

    def _read_border_port(self) -> Border:
        from aspose.words_foss.model.nrx import nrxxmlutil
        border = Border()
        is_auto = True
        while self.move_to_next_attribute():
            local_name = self.local_name
            if local_name == "val":
                # This allows us to distinguish "nil" from "none" because in
                # the line style we only have None.
                if self.value == "nil":
                    return Border.create_nil_border()
                border.line_style_internal = self.read_line_style()
            elif local_name == "sz":
                border.raw_line_width = self.value_as_int
            elif local_name == "space":
                border.raw_distance_from_text = self.value_as_int
            elif local_name == "color":
                is_auto = self.value == "auto"
                border.color_internal = nrxxmlutil.xml_to_color(self.value)
            elif local_name == "shadow":
                border.shadow = self.value_as_bool
            elif local_name == "frame":
                border.frame = self.value_as_bool
            elif local_name == "themeColor":
                border.theme_color_internal = self.value
            elif local_name == "themeShade":
                border.theme_shade = self.value
            elif local_name == "themeTint":
                border.theme_tint = self.value
            elif local_name == "bdrwidth":
                # Not supported attribute of WML 2003 format
                self.warn(WarningType.MinorFormattingLoss, WarningSource.Nrx,
                          warningstrings.NotSupportedAttribute.format(self.local_name))
            else:
                self.warn_of_unexpected_attribute()

        if border.line_style == LineStyle.None_ and not is_auto:
            # Cell inherits table border only if color is 'auto' and both space and sz is 0.
            border.is_nil = True

        return border

    def read_cell_spacing(self, cInfo: OoxmlComplianceInfo) -> PreferredWidth:
        if self.read_attribute("type", "nil") != "nil":
            return self.read_length(cInfo)
        return None

    def read_double_attribute(self, *args) -> float:
        if _fast_paths.ENABLED:
            value = _fast_nodes.read_double_attribute(self, *args)
            if value is not _fast_paths.DECLINED:
                return value
        return self._nrx_read_double_attribute_port(*args)

    def _nrx_read_double_attribute_port(self, *args) -> float:
        if len(args) == 2:
            return AnyXmlReader.read_double_attribute(self, *args)
        return AnyXmlReader.read_double_attribute(self, "val", args[0])

    def read_length(self, cInfo: OoxmlComplianceInfo) -> PreferredWidth:
        if _fast_paths.ENABLED:
            width = _fast_props.read_length(self, cInfo)
            if width is not _fast_paths.DECLINED:
                return width
        return self._read_length_port(cInfo)

    def _read_length_port(self, cInfo: OoxmlComplianceInfo) -> PreferredWidth:
        # If w:w attribute is not specified MS Word defaults it to "0".
        w = 0
        # If w:type attribute is not specified and if w:w attribute has no unit
        # MS Word defaults it to "auto".
        width_type = PreferredWidthType.Auto

        is_percentage = False
        is_universal_measure = False
        has_type = False

        while self.move_to_next_attribute():
            local_name = self.local_name
            if local_name == "w":
                is_percentage = NrxXmlReader_partial_part_1.is_percentage(self.value)
                is_universal_measure = (not is_percentage) and self.is_universal_measure(self.value)
                if is_universal_measure:
                    # Conversion to twips
                    w = self.get_value_as_twips(cInfo)
                    if cInfo is not None:
                        cInfo.mark_as_iso_transitional()
                elif is_percentage:
                    # Conversion to 50ths of percent
                    num = self.value[:-1]
                    parsed = formatterpal.parse_double(num)
                    if math.isfinite(parsed):
                        parsed = float(math.floor(parsed))
                    w = mathutil.double_to_int(parsed * PreferredWidth.PercentFactor)
                    if cInfo is not None:
                        cInfo.mark_as_iso_transitional()
                else:
                    w = formatterpal.xml_to_short_int(self.value)
            elif local_name == "type":
                width_type = styleconvertutil.xml_to_length_type(self.value)
                has_type = True
            else:
                self.warn_of_unexpected_attribute()

        # If value of the 'type' attribute and actual measurement specified by the 'w' attribute
        # are contradictory, the type specified by the 'type' attribute shall be ignored.
        # MS Word uses the 'pt' unit in values of the 'w' attribute when the type attribute is 'auto'.
        if is_percentage:
            width_type = PreferredWidthType.Percent
        elif (not has_type) or (
                is_universal_measure and ((width_type == PreferredWidthType.Percent) or (width_type == 0))):
            width_type = PreferredWidthType.Points

        return PreferredWidth.from_raw_safe(width_type, w)

    def read_length_in_twips(self, cInfo: OoxmlComplianceInfo) -> int:
        return self.read_length(cInfo).value_raw

    def read_line_style(self) -> LineStyle:
        return LineStyle.None_

    def read_shading(self) -> Shading:
        if _fast_paths.ENABLED:
            shading = _fast_nodes.read_shading(self)
            if shading is not None:
                return shading
        return self._read_shading_port()

    def _read_shading_port(self) -> Shading:
        from aspose.words_foss.model.nrx import nrxxmlutil
        shading = Shading()
        while self.move_to_next_attribute():
            local_name = self.local_name
            if local_name == "val":
                shading.texture = styleconvertutil.xml_to_texture_index(self.value)
            elif local_name == "color":
                shading.foreground_pattern_color_internal = nrxxmlutil.xml_to_color(self.value)
            elif local_name == "fill":
                shading.background_pattern_color_internal = nrxxmlutil.xml_to_color(self.value)
            elif local_name == "themeColor":
                shading.theme_color = self.value
            elif local_name == "themeShade":
                shading.theme_shade = self.value
            elif local_name == "themeTint":
                shading.theme_tint = self.value
            elif local_name == "themeFill":
                shading.theme_fill = self.value
            elif local_name == "themeFillShade":
                shading.theme_fill_shade = self.value
            elif local_name == "themeFillTint":
                shading.theme_fill_tint = self.value
            else:
                self.warn_of_unexpected_attribute()
        return shading

    def read_val_as_half_points(self, complianceInfo: OoxmlComplianceInfo) -> int:
        if _fast_paths.ENABLED:
            value = _fast_nodes.read_val_as_half_points(self, complianceInfo)
            if value is not _fast_paths.DECLINED:
                return value
        return self._read_val_as_half_points_port(complianceInfo)

    def _read_val_as_half_points_port(self, complianceInfo: OoxmlComplianceInfo) -> int:
        return mathutil.double_to_int(
            self.convert_universal_measure(self.read_val(), NrxUnit.HalfPoints, complianceInfo))

    def read_val_as_twips(self, complianceInfo: OoxmlComplianceInfo) -> int:
        if _fast_paths.ENABLED:
            value = _fast_nodes.read_val_as_twips(self, complianceInfo)
            if value is not _fast_paths.DECLINED:
                return value
        return self._read_val_as_twips_port(complianceInfo)

    def _read_val_as_twips_port(self, complianceInfo: OoxmlComplianceInfo) -> int:
        return mathutil.double_to_int(
            self.convert_universal_measure(self.read_val(), NrxUnit.Twips, complianceInfo))

    @staticmethod
    def try_convert_universal_measure(value: str, targetUnit: NrxUnit,
                                      complianceInfo: OoxmlComplianceInfo) -> float:
        result = math.nan
        if stringutil.has_chars(value):
            # The index of a character where number part ends and units part starts,
            # that is index of the last character of the unit (which is before digit).
            split_index = len(value) - 1
            while split_index >= 0 and not ("0" <= value[split_index] <= "9"):
                split_index -= 1

            numeric_part = value[:split_index + 1]
            if not stringutil.has_chars(numeric_part):
                return math.nan

            value_has_units_part = split_index < len(value) - 1

            numeric_val = formatterpal.try_parse_double_invariant(numeric_part)
            if math.isnan(numeric_val):
                return math.nan

            # WORDSNET-11357 Should truncate values that have not units part.
            if not value_has_units_part:
                numeric_val = mathutil.cast_double_to_int(numeric_val)

            source_unit = NrxXmlReader_partial_part_1.unit_from_string(
                value[split_index + 1:], targetUnit)

            # WORDSNET-25829 Read zero value in case of invalid measurement.
            if source_unit == NrxUnit.None_:
                result = 0.0
            else:
                from aspose.words_foss.model.nrx import nrxxmlutil
                result = nrxxmlutil.convert_measure(numeric_val, source_unit, targetUnit)

                if value_has_units_part and complianceInfo is not None:
                    complianceInfo.mark_as_iso_transitional()
        return result

    @staticmethod
    def try_convert_universal_measure_to_emus(value: str, complianceInfo: OoxmlComplianceInfo) -> float:
        return NrxXmlReader_partial_part_1.try_convert_universal_measure(
            value, NrxUnit.Emus, complianceInfo)

    @staticmethod
    def unit_from_string(unit: str, targetUnit: NrxUnit) -> NrxUnit:
        if unit == "in":
            result = NrxUnit.Inch
        elif unit == "pt":
            result = NrxUnit.Point
        elif unit == "mm":
            result = NrxUnit.Millimeter
        elif unit == "cm":
            result = NrxUnit.Centimeter
        elif unit in ("pc", "pi"):
            result = NrxUnit.Pica
        elif unit == "":
            # unitless values have target units.
            result = targetUnit
        elif unit in ("UL", "\n"):
            result = NrxUnit.None_
        else:
            # we don't expect other units, so throw
            text = "" if unit is None else unit
            raise ArgumentOutOfRangeException(f"Unknown universal measure {text}")
        return result

    @property
    def value_as_bool(self) -> bool:
        return self.xml_to_bool(self.value)

    @staticmethod
    def xml_to_bool(value: str) -> bool:
        if value in ("on", "1", "true", "t"):
            return True
        if value in ("off", "0", "false", "f"):
            return False
        # WORDSNET-28064 Invalid bool attribute value.
        if value == "00":
            return False
        text = "" if value is None else value
        raise InvalidOperationException(
            f"Unknown value '{text}' for an 'onOffType' attribute.")

    @staticmethod
    def xml_to_percent(val: str, cInfo: OoxmlComplianceInfo) -> int:
        if NrxXmlReader_partial_part_1.is_percentage(val):
            if cInfo is not None:
                cInfo.mark_as_iso_transitional()
            return mathutil.double_to_int(formatterpal.parse_double(val[:-1]))
        else:
            return formatterpal.xml_to_int(val)