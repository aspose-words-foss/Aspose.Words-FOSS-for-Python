from __future__ import annotations

import re
from enum import Enum
from typing import overload

from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.document.saveformat import SaveFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

_FORMAT_ITEM = re.compile(r"\{\{|\}\}|\{(\d+)(?:,(-?\d+))?(?::([^{}]*))?\}")


def _format_arg(value: object, spec: str | None) -> str:
    if value is None:
        return ""
    if isinstance(value, Enum) and not spec:
        return value.name
    if not spec or not isinstance(value, (int, float)):
        return str(value)
    letter = spec[0]
    digits = spec[1:]
    width = int(digits) if digits.isdigit() else None
    if letter in "Xx" and isinstance(value, int):
        bits = 0xFFFFFFFF if -(1 << 31) <= value <= 0xFFFFFFFF else 0xFFFFFFFFFFFFFFFF
        return format(value & bits, letter).zfill(width or 0)
    if letter in "Dd" and isinstance(value, int):
        return ("-" if value < 0 else "") + str(abs(value)).zfill(width or 0)
    if letter in "Ff":
        return format(value, ".%df" % (2 if width is None else width))
    if letter in "Nn":
        return format(value, ",.%df" % (2 if width is None else width))
    return str(value)


def _align(text: str, alignment: str | None) -> str:
    if alignment is None:
        return text
    width = int(alignment)
    return text.rjust(width) if width >= 0 else text.ljust(-width)


def _string_format(template: str, args) -> str:
    def replace(match: re.Match) -> str:
        token = match.group(0)
        if token == "{{":
            return "{"
        if token == "}}":
            return "}"
        value = args[int(match.group(1))]
        return _align(_format_arg(value, match.group(3)), match.group(2))

    return _FORMAT_ITEM.sub(replace, template)


def _warn_with_format(warningCallback, warningType, warningSource, description, args) -> None:
    # The C# string.Format path: taken whenever the params array is passed,
    # even when it is empty.
    if warningCallback is not None:
        warningCallback.warning(
            WarningInfo(warningType, warningSource, _string_format(description, args))
        )


def to_load_warning_source(lf: LoadFormat) -> WarningSource:
    if lf in (
        LoadFormat.Docm,
        LoadFormat.Dotm,
        LoadFormat.Dotx,
        LoadFormat.FlatOpc,
        LoadFormat.FlatOpcMacroEnabled,
        LoadFormat.FlatOpcTemplate,
        LoadFormat.FlatOpcTemplateMacroEnabled,
        LoadFormat.Docx,
    ):
        return WarningSource.Docx
    if lf == LoadFormat.Rtf:
        return WarningSource.Rtf
    if lf == LoadFormat.WordML:
        return WarningSource.WordML
    if lf == LoadFormat.Odt:
        return WarningSource.Odt
    if lf == LoadFormat.Doc:
        return WarningSource.Doc
    if lf == LoadFormat.Text:
        return WarningSource.Text
    if lf == LoadFormat.Pdf:
        return WarningSource.Pdf
    if lf == LoadFormat.Markdown:
        return WarningSource.Markdown
    if lf in (LoadFormat.Mhtml, LoadFormat.Html):
        return WarningSource.Html
    if lf == LoadFormat.Chm:
        return WarningSource.Chm
    return WarningSource.Unknown


def to_save_warning_source(sf: SaveFormat) -> WarningSource:
    if sf in (
        SaveFormat.Docm,
        SaveFormat.Dotm,
        SaveFormat.Dotx,
        SaveFormat.FlatOpc,
        SaveFormat.FlatOpcMacroEnabled,
        SaveFormat.FlatOpcTemplate,
        SaveFormat.FlatOpcTemplateMacroEnabled,
        SaveFormat.Docx,
    ):
        return WarningSource.Docx
    if sf == SaveFormat.Rtf:
        return WarningSource.Rtf
    if sf == SaveFormat.WordML:
        return WarningSource.WordML
    if sf in (SaveFormat.Odt, SaveFormat.Ott):
        return WarningSource.Odt
    if sf == SaveFormat.Doc:
        return WarningSource.Doc
    if sf == SaveFormat.Text:
        return WarningSource.Text
    if sf == SaveFormat.Pdf:
        return WarningSource.Pdf
    if sf == SaveFormat.Markdown:
        return WarningSource.Markdown
    if sf in (SaveFormat.Mhtml, SaveFormat.Html):
        return WarningSource.Html
    if sf in (SaveFormat.XamlFixed, SaveFormat.XamlFlow, SaveFormat.XamlFlowPack):
        return WarningSource.Xaml
    if sf in (SaveFormat.Xps, SaveFormat.OpenXps):
        return WarningSource.Xps
    return WarningSource.Unknown


@overload
def warn(warningCallback: IWarningCallback, warningType: WarningType, warningSource: WarningSource, description: str, /) -> None: ...
@overload
def warn(warningCallback: IWarningCallback, warningType: WarningType, warningSource: WarningSource, description: str, /, *args: object) -> None: ...
def warn(warningCallback: IWarningCallback, warningType: WarningType, warningSource: WarningSource, description: str, /, *args: object) -> None:
    if args:
        _warn_with_format(warningCallback, warningType, warningSource, description, args)
    elif warningCallback is not None:
        warningCallback.warning(WarningInfo(warningType, warningSource, description))


@overload
def warn_data_loss(warningCallback: IWarningCallback, warningSource: WarningSource, description: str, /, *args: object) -> None: ...
@overload
def warn_data_loss(warningCallback: IWarningCallback, description: str, /, *args: object) -> None: ...
def warn_data_loss(warningCallback: IWarningCallback, warningSource: WarningSource | str, /, *args: str | object) -> None:
    if isinstance(warningSource, WarningSource):
        description, *rest = args
        _warn_with_format(warningCallback, WarningType.DataLoss, warningSource, description, rest)
    else:
        _warn_with_format(warningCallback, WarningType.DataLoss, WarningSource.Unknown, warningSource, args)


@overload
def warn_unexpected(warningCallback: IWarningCallback, warningSource: WarningSource, description: str, /, *args: object) -> None: ...
@overload
def warn_unexpected(warningCallback: IWarningCallback, description: str, /, *args: object) -> None: ...
def warn_unexpected(warningCallback: IWarningCallback, warningSource: WarningSource | str, /, *args: str | object) -> None:
    if isinstance(warningSource, WarningSource):
        description, *rest = args
        _warn_with_format(warningCallback, WarningType.UnexpectedContent, warningSource, description, rest)
    else:
        _warn_with_format(warningCallback, WarningType.UnexpectedContent, WarningSource.Unknown, warningSource, args)