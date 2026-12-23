from __future__ import annotations
from enum import Enum
from typing import overload

from aspose.foundation.warnings.iwarningcallbackcore import IWarningCallbackCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.warnings.warningsourcecore import WarningSourceCore
    from aspose.foundation.warnings.warningtypecore import WarningTypeCore
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.document.warninginfo import WarningInfo
else:
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')


_BAD_INDEX = ("Index (zero based) must be greater than or equal to zero "
              "and less than the size of the argument list.")
_BAD_FORMAT = "Input string was not in a correct format."


def _format_integer(value: int, spec: str) -> str:
    kind = spec[:1]
    digits = spec[1:]
    count = int(digits) if digits.isdigit() else None
    if kind in ('X', 'x'):
        if -2 ** 31 <= value < 2 ** 31:
            value &= 0xFFFFFFFF
        else:
            value &= 0xFFFFFFFFFFFFFFFF
        width = count or 0
        return format(value, ('0%d' % width if width else '') + kind)
    if kind == 'D':
        width = count or 0
        return ('-' if value < 0 else '') + format(abs(value), ('0%d' % width if width else '') + 'd')
    if kind == 'F':
        return format(value, '.%df' % (2 if count is None else count))
    if kind == 'N':
        return format(value, ',.%df' % (2 if count is None else count))
    return str(value)


def _format_argument(value: object, spec: str) -> str:
    if value is None:
        return ''
    if isinstance(value, Enum) and not spec:
        return str(value.name)
    if spec and isinstance(value, int) and not isinstance(value, bool):
        return _format_integer(int(value), spec)
    return str(value)


def _string_format(template: str, *args: object) -> str:
    out = []
    i = 0
    while i < len(template):
        ch = template[i]
        if ch == '{' and template[i + 1:i + 2] == '{':
            out.append('{')
            i += 2
        elif ch == '}' and template[i + 1:i + 2] == '}':
            out.append('}')
            i += 2
        elif ch == '{':
            end = template.find('}', i + 1)
            if end < 0:
                raise ValueError(_BAD_FORMAT)
            head, _, spec = template[i + 1:end].partition(':')
            index_text, _, align_text = head.partition(',')
            index = int(index_text)
            if not 0 <= index < len(args):
                raise ValueError(_BAD_INDEX)
            text = _format_argument(args[index], spec)
            alignment = int(align_text) if align_text else 0
            if alignment > 0:
                text = text.rjust(alignment)
            elif alignment < 0:
                text = text.ljust(-alignment)
            out.append(text)
            i = end + 1
        elif ch == '}':
            raise ValueError(_BAD_FORMAT)
        else:
            out.append(ch)
            i += 1
    return ''.join(out)


class WarningCallbackCoreAdapter(IWarningCallbackCore):

    def __init__(self, warningCallback: IWarningCallback) -> None:
        self.__warning_callback: IWarningCallback = warningCallback

    @overload
    def warn(self, warningType: WarningTypeCore, source: WarningSourceCore, description: str, /) -> None: ...

    @overload
    def warn(self, warningType: WarningTypeCore, source: WarningSourceCore, format: str, formatArgument: object, /) -> None: ...

    @overload
    def warn(self, warningType: WarningTypeCore, source: WarningSourceCore, format: str, arg0: object, arg1: object, /) -> None: ...

    def warn(self, warningType: WarningTypeCore, source: WarningSourceCore, description: str, formatArgument: object = ..., arg1: object = ..., /) -> None:
        if self.__warning_callback is None:
            return
        if arg1 is not ...:
            description = _string_format(description, formatArgument, arg1)
        elif formatArgument is not ...:
            description = _string_format(description, formatArgument)
        warning_type = WarningInfo.convert_warning_type_core_to_warning_type(warningType)
        source_value = WarningInfo.convert_warning_source_core_to_warning_source(source)
        self.__warning_callback.warning(WarningInfo(warning_type, source_value, description))