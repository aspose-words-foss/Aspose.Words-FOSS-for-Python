from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing import drknowncolors
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.xml.base64splitter import Base64Splitter
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.nrx import nrxrunenum
    from aspose.words_foss.model.nrx.nrxunit import NrxUnit
    from aspose.words_foss.model.revisions.paragraphnumberrevision import ParagraphNumberRevision
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    drknowncolors = _lazy_import(globals(), 'drknowncolors', 'aspose.foundation.drawing', 'drknowncolors')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    Base64Splitter = _lazy_import(globals(), 'Base64Splitter', 'aspose.foundation.xml.base64splitter', 'Base64Splitter')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')
    nrxrunenum = _lazy_import(globals(), 'nrxrunenum', 'aspose.words_foss.model.nrx', 'nrxrunenum')
    NrxUnit = _lazy_import(globals(), 'NrxUnit', 'aspose.words_foss.model.nrx.nrxunit', 'NrxUnit')

__color_trim_chars: list[str] = ['#']


def border_name_to_cell_attr(border: str) -> int:
    if border == "top":
        return cellattr.BorderTop
    if border == "bottom":
        return cellattr.BorderBottom
    if border == "left" or border == "start":
        return cellattr.BorderLeft
    if border == "right" or border == "end":
        return cellattr.BorderRight
    if border == "tl2br":
        return cellattr.BorderDiagonalDown
    if border == "tr2bl":
        return cellattr.BorderDiagonalUp
    if border == "insideH":
        return cellattr.BorderHorizontal
    if border == "insideV":
        return cellattr.BorderVertical
    raise InvalidOperationException("Invalid border name.")


def bytes_to_base_64_attribute(value: list[int]) -> str:
    return Base64Splitter.convert(value, "\n")


def color_to_xml(color: DrColor) -> str:
    if color.is_empty:
        return "auto"
    else:
        # RK I don't like this hack of removing "0x" at the beginning.
        return formatterpal.int_to_str_x_8(color.to_argb())[2:]


def convert_measure(sourceValue: float, sourceUnit: NrxUnit, targetUnit: NrxUnit) -> float:
    result = sourceValue
    if sourceUnit != targetUnit:  # only convert to points if values are not in desired target units
        inPoints = sourceValue / nrx_unit_to_multiplier(sourceUnit)
        result = inPoints * nrx_unit_to_multiplier(targetUnit)
    return result


def get_original(numberRevision: ParagraphNumberRevision) -> str:
    numFormat = numberRevision.number_format
    numValues = numberRevision.number_values
    numStyles = numberRevision.number_styles

    # RK Creating string build each time is not a very good idea.
    # To avoid this, should be an instance method on revision writer or something like that.
    strBuilder = StringBuilder()

    numFormatIndex = 0
    valueIndex = 0

    while numFormatIndex < len(numFormat):
        strBuilder.append(list_level_to_xml(ord(numFormat[numFormatIndex])))
        numFormatIndex += 1
        strBuilder.append(":")
        if not (0 <= valueIndex < len(numValues)):
            raise IndexOutOfRangeException()
        strBuilder.append(formatterpal.int_to_xml(numValues[valueIndex]))
        strBuilder.append(":")
        if not (0 <= valueIndex < len(numStyles)):
            raise IndexOutOfRangeException()
        strBuilder.append(formatterpal.int_to_xml(int(numStyles[valueIndex])))
        strBuilder.append(":")

        if numFormatIndex < len(numFormat):
            separator = numFormat[numFormatIndex]

            if separator > '\x0008':
                strBuilder.append(separator)
                numFormatIndex += 1

        valueIndex += 1

    return strBuilder.to_string()


def get_shape_id(shape: ShapeBase) -> str:
    return "_x0000_" + ("i" if shape.is_inline else "s") + formatterpal.int_to_str_d_4(shape.id)


def hex_8_to_int(value: str) -> int:
    # ISO/IEC 29500-1, 17.18.50  ST_LongHexNumber.
    # This simple type's contents have a length of exactly 8 hexadecimal digit(s).
    max_hex_length = 8

    if len(value) > max_hex_length:
        value = value[len(value) - max_hex_length:]

    return hex_to_int(value)


def hex_color_string_to_color(value: str) -> DrColor:
    xmlColor = hex_to_int(value)
    r = (xmlColor & 0x00ff0000) >> 16
    g = (xmlColor & 0x0000ff00) >> 8
    b = (xmlColor & 0x000000ff)
    return DrColor(r, g, b)


def hex_to_bytes(hex: str, desiredLength: int) -> list[int]:
    array = stringutil.hex_to_bytes(hex)
    if len(array) == desiredLength:
        return array

    newArray = [0] * desiredLength
    count = min(desiredLength, len(array))
    for i in range(count):
        newArray[i] = array[i]

    return newArray


def hex_to_bytes_reversed(hex: str, bytes: list[int], start: int) -> None:
    # RK Bad practice. Start was meaning one thing, now it means another thing.
    # Should be a different local variable with an apprpriate name.
    start = start + len(hex) // 2 - 1
    for i in range(0, len(hex), 2):
        value = formatterpal.parse_hex(hex[i:i + 2])
        if not (0 <= start < len(bytes)):
            raise IndexOutOfRangeException()
        bytes[start] = value & 0xFF
        start -= 1


def hex_to_int(value: str) -> int:
    return formatterpal.parse_hex(value)


def int_array_to_xml(values: list[int]) -> str:
    # RK Creating string build each time is not a very good idea.
    # Used only by VmlDiagramWriter, so should be moved there and made an instance method.
    sb = StringBuilder()

    for value in values:
        sb.append(formatterpal.int_to_xml(value))
        sb.append(',')

    # remove last comma
    if sb.length > 0:
        sb.length -= 1

    return sb.to_string()


@overload
def int_to_hex(bytes: list[int], startIndex: int, /) -> str: ...
@overload
def int_to_hex(value: int, /) -> str: ...
@overload
def int_to_hex(value: object, /) -> str: ...
def int_to_hex(bytes: list[int] | int | object, startIndex: int = ..., /) -> str:
    if startIndex is not ...:
        return stringutil.bytes_to_hex(bytes, startIndex, 4, True)
    if isinstance(bytes, int) and not isinstance(bytes, bool):
        return formatterpal.int_to_str_x_8(bytes)
    return None


def is_hex_color_string(value: str) -> bool:
    if len(value) != 6:
        return False

    for ch in value:
        if not stringutil.is_hex_digit(ch):
            return False

    return True


def is_on_off_value(value: str) -> bool:
    return value in ("on", "1", "true", "t", "off", "0", "false", "f")


def list_level_to_xml(value: int) -> str:
    return "%" + str(value + 1)


def nrx_unit_to_multiplier(unit: NrxUnit) -> float:
    if unit == NrxUnit.Inch:
        return 1 / convertutilcore.PointsPerInch
    if unit == NrxUnit.Millimeter:
        return 1 / convertutilcore.PointsPerMm
    if unit == NrxUnit.Centimeter:
        return 1 / convertutilcore.PointsPerCm
    if unit == NrxUnit.Pica:
        return 1.0 / 12.0  # 1 pica = 12 points.
    if unit == NrxUnit.Point:
        return 1.0
    if unit == NrxUnit.HalfPoints:
        return 2.0
    if unit == NrxUnit.Twips:
        return 20.0
    if unit == NrxUnit.Emus:
        return convertutilcore.EmusPerPoint
    if unit == NrxUnit.HundredthsOfPoint:
        return 100.0
    raise InvalidOperationException("Unsupported units.")


def number_format_to_xml(numberFormat: str) -> str:
    for i in range(ListLevel.MinLevel, ListLevel.MaxLevels):
        numberFormat = numberFormat.replace(chr(i), list_level_to_xml(i))

    return numberFormat


def set_font_name_if_has_chars(runPr: RunPr, key: int, name: str, isTheme: bool) -> None:
    if stringutil.has_chars(name):
        if isTheme:
            fontName = ComplexFontName.from_theme(nrxrunenum.xml_to_theme_font(name))
        else:
            fontName = ComplexFontName.from_name(name)

        # WORDSNET-22517 If we set theme font, but it is actually not a theme font (for example, theme
        # font name is invalid), then we should ignore this name and take it from the global defaults.
        if isTheme and not fontName.is_theme_font:
            # WORDSNET-28435 Do not override font that already set.
            if not runPr.contains(key):
                fontName = runPr.fetch_inherited_attr(key)
                runPr.set_attr(key, fontName)
        else:
            runPr.set_attr(key, fontName)


def try_hex_to_int(value: str) -> int:
    return formatterpal.try_parse_hex(value)


def try_parse_id(id: str) -> int:
    if not stringutil.has_chars(id):
        return -2147483648

    # WORDSNET-12060 Id string has value with decimal point.
    startIndex = len(id) - 1
    while startIndex >= 0 and (("0" <= id[startIndex] <= "9") or id[startIndex] == "."):
        startIndex -= 1

    return formatterpal.try_parse_int_portion(id[startIndex + 1:])


def version_number_to_xml(versionNumber: int) -> str:
    # Generate version number string in X.YYYY format.
    # High 16 bit value contains version number X,
    # low 16 bit value contains build number YYYY.
    versionHigh = versionNumber >> 16
    # C# % keeps the sign of the dividend.
    versionLow = abs(versionNumber) % 65536
    if versionNumber < 0:
        versionLow = -versionLow

    version = formatterpal.int_to_xml(versionHigh)

    version = version + "." + formatterpal.int_to_str_d_4(versionLow)

    return version


def xml_to_color(value: str) -> DrColor:
    value = CultureInfo.current_culture.text_info.to_lower(value)

    if value == "auto":
        return DrColor.Empty

    # RESILIENCY WORDSNET-21462 The problem occurred because there was '#' at the beginning of color code string.
    # Color code parser did not recognize such code as valid.
    # Fixed by trimming '#' character from the color code string.
    value = value.strip("".join(__color_trim_chars))

    if is_hex_color_string(value):
        return hex_color_string_to_color(value)

    return drknowncolors.from_name(value)


def xml_to_list_level(numberFormat: str) -> str:
    # Number format contains chars 0x00 - 0x08 which designate placeholders for level numbers.
    # They are represented as %1 - %9 in WordML.
    for i in range(10):
        numberFormat = numberFormat.replace("%" + str(i + 1), chr(i))

    return numberFormat


def xml_to_version_number(version: str) -> int:
    versionNumber = 0

    if stringutil.has_chars(version):
        # This comes as something like "11.5604" which must be translated to high and low 16 bit values.
        # It can also be "12" with no dot separator and sub-version digits, so be careful.
        versionParts = version.split(".")
        high = formatterpal.xml_to_int(versionParts[0])
        low = 0

        if len(versionParts) > 1:
            low = formatterpal.xml_to_int(versionParts[1])

        versionNumber = ((high << 16) | low)
        # Wrap to a 32-bit signed int as unchecked C# does.
        versionNumber = ((versionNumber + 2147483648) & 4294967295) - 2147483648

    return versionNumber