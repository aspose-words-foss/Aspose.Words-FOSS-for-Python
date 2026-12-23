from __future__ import annotations
import typing

from dotnet.exceptions import Exception
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.customtextreader import CustomTextReader
    from dotnet.encoding import Encoding
    from aspose.words_foss.rw.html.reader.htmlformatdetector import HtmlFormatDetector
else:
    CustomTextReader = _lazy_import(globals(), 'CustomTextReader', 'aspose.foundation.common.customtextreader', 'CustomTextReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    HtmlFormatDetector = _lazy_import(globals(), 'HtmlFormatDetector', 'aspose.words_foss.rw.html.reader.htmlformatdetector', 'HtmlFormatDetector')


def detect(encoding: Encoding, htmlStream: typing.IO[bytes]) -> Encoding:
    if encoding is None:
        # The format detector only supplies the encoding here; its verdict on the format is not used.
        text_reader = CustomTextReader(htmlStream, None)
        try:
            file_format_info = HtmlFormatDetector.detect(text_reader)
        finally:
            text_reader.rewind_stream()
        encoding = file_format_info.encoding

    # HTML 5 replacement: a declared ISO encoding is replaced by its windows counterpart.
    encoding = replace_with_windows_encoding(encoding)

    return encoding


def replace_with_windows_encoding(encoding: Encoding) -> Encoding:
    web_name = encoding.web_name
    if web_name in ("us-ascii", "iso-8859-1"):
        return Encoding.get_encoding("windows-1252")
    if web_name == "iso-8859-9":
        return Encoding.get_encoding("windows-1254")
    return encoding


def try_to_replace_encoding(inputEncoding: Encoding, desiredEncodingName: str) -> Encoding:
    try:
        desired_encoding = Encoding.get_encoding(desiredEncodingName)
    except Exception:
        return inputEncoding
    return inputEncoding if desired_encoding is Encoding.UTF8 else desired_encoding