from __future__ import annotations

import math
import re
from typing import overload

from aspose.words_foss.model.drawing.imagedata import ImageData
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')

__factor: float = 100000.0
__dml_per_percent: float = 1000.0
__vml_per_percent: float = 10.0
__contrast_range: float = ImageData.ContrastMax - ImageData.ContrastMin
__brightness_range: float = ImageData.BrightnessMax - ImageData.BrightnessMin
__dml_fixed_percent_max: int = 100000
__dml_fixed_percent_min: int = -100000
__dml_fixed_percen_range: int = __dml_fixed_percent_max - __dml_fixed_percent_min
__dml_to_brightness_ratio: float = __dml_fixed_percen_range / __brightness_range
__dml_to_contrast_ratio: float = __dml_fixed_percen_range / __contrast_range
__content_regex: re.Pattern[str] = re.compile(r"-?[0-9]+(\.[0-9]+)?%")


def brightness_fixed_to_dml(value: int) -> int:
    return mathutil.double_to_int(convertutilcore.fixed_to_double(value) * __dml_to_brightness_ratio)


def contrast_fixed_to_dml(value: int) -> int:
    # Convert model contrast value into percent 0.0 to 1.0.
    percent = ImageData.contrast_to_percent(convertutilcore.fixed_to_double(value))
    # Scale back to OOXML range and transpose.
    return mathutil.double_to_int((percent * __dml_to_contrast_ratio) - (-__dml_fixed_percent_min))


def dml_to_brightness_fixed(value: int) -> int:
    return convertutilcore.double_to_fixed(value / __dml_to_brightness_ratio)


def dml_to_contrast_fixed(value: int) -> int:
    # Transpose the value to make positive and then scale down to the 0.0 to 1.0 range.
    percent = (value + (-__dml_fixed_percent_min)) / __dml_to_contrast_ratio
    # Now convert to model contrast value.
    return convertutilcore.double_to_fixed(ImageData.percent_to_contrast(percent))


def dml_to_percent_fixed(value: int) -> int:
    return convertutilcore.double_to_fixed(from_dml_percent(value))


def dml_to_vml_percent(value: float) -> int:
    # In VML value is integer 1/10th percent. In DML 1/1000th percent.
    return mathutil.double_to_int(value * __vml_per_percent / __dml_per_percent)


@overload
def from_dml_percent(value: float, /) -> float: ...
@overload
def from_dml_percent(value: str, defaultValue: float, /) -> float: ...
def from_dml_percent(value: float | str, defaultValue: float = ..., /) -> float:
    if defaultValue is ...:
        return value / __factor
    number = formatterpal.try_parse_double_invariant(value)
    return number / __factor if not math.isnan(number) else defaultValue


@overload
def from_percent(value: str, defaultValue: float, /) -> float: ...
@overload
def from_percent(value: str, /) -> float: ...
def from_percent(value: str, defaultValue: float = ..., /) -> float:
    if defaultValue is ...:
        defaultValue = 0.0
    if not is_percent_with_sign(value):
        return defaultValue
    # Trim % from the end: Substring(0, Length - 1) removes one UTF-16 code unit.
    num = value.encode("utf-16-le", "surrogatepass")[:-2].decode("utf-16-le", "surrogatepass")
    return formatterpal.parse_double(num) / 100


@overload
def from_percent_or_dml_percent(value: str, defaultValue: float, complianceInfo: OoxmlComplianceInfo, /) -> float: ...
@overload
def from_percent_or_dml_percent(value: str, complianceInfo: OoxmlComplianceInfo, /) -> float: ...
def from_percent_or_dml_percent(value: str, defaultValue: float | OoxmlComplianceInfo, complianceInfo: OoxmlComplianceInfo = ..., /) -> float:
    if complianceInfo is ...:
        complianceInfo = defaultValue
        defaultValue = 0.0
    if is_percent_with_sign(value):
        if complianceInfo is not None:
            complianceInfo.mark_as_iso_transitional()
        return from_percent(value, defaultValue)
    return from_dml_percent(value, defaultValue)


def is_percent_with_sign(value: str) -> bool:
    return stringutil.has_chars(value) and __content_regex.search(value) is not None


def percent_fixed_to_dml(value: int) -> int:
    return mathutil.double_to_int(to_dml_percent(convertutilcore.fixed_to_double(value)))


def to_dml_percent(fraction: float) -> float:
    return fraction * __factor


def to_dml_percent_precision(value: float) -> float:
    # Round to 5 decimal places, halves away from zero, as System.Math.Round does.
    if abs(value) < 1e16:
        power10 = 1e5
        fraction, integer = math.modf(value * power10)
        if abs(fraction) >= 0.5:
            integer += math.copysign(1.0, fraction)
        value = integer / power10
    return value


def to_percent(fraction: float) -> str:
    return formatterpal.double_to_str_9_decimals(fraction * 100.0) + "%"


def to_percent_or_dml_percent(fraction: float, isIsoStrict: bool) -> str:
    if isIsoStrict:
        return to_percent(fraction)
    return formatterpal.double_to_str_n_decimals(to_dml_percent(fraction), 0)


def vml_to_dml_percent(value: float) -> float:
    return value * __dml_per_percent / __vml_per_percent