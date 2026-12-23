from __future__ import annotations
from aspose.words_foss.model.document.loadformat import LoadFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common.customtextreader import CustomTextReader
    from dotnet.encoding import Encoding
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.document.fileformatinfo import FileFormatInfo
    from aspose.words_foss.rw.mhtml.reader.readheaderresult import ReadHeaderResult
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    FileFormatInfo = _lazy_import(globals(), 'FileFormatInfo', 'aspose.words_foss.model.document.fileformatinfo', 'FileFormatInfo')
    ReadHeaderResult = _lazy_import(globals(), 'ReadHeaderResult', 'aspose.words_foss.rw.mhtml.reader.readheaderresult', 'ReadHeaderResult')

__supported_content_type_prefixes: list[str] = ["multipart/", "text/", "image/"]


def detect(textReader: CustomTextReader) -> FileFormatInfo:
    textReader.set_encoding_latin()

    # Internet Message Format Specification (RFC 2045) states that a MIME-Version
    # header field is required at the top level of a message, and that a default
    # RFC 822 message without a Content-Type header is plain US-ASCII text.
    # So we should not detect document as Mhtml, if there is neither Content-Type
    # nor MIME-Version header.
    header_found = False
    while not header_found:
        # WORDSNET-13191 Aspose.Words reads MHTML as a text file.
        # Only the empty line causes the parsing interrupt.
        # Lines with an incorrect format are ignored.
        result, header_name = read_header_name(textReader)
        if result == ReadHeaderResult.ContainsIllegalChars:
            continue
        elif result == ReadHeaderResult.EmptyLine:
            return None
        elif result == ReadHeaderResult.Success:
            # Do nothing. It's ok.
            pass
        else:
            pass

        header_value = read_header_value(textReader)
        if header_value is None:
            return None

        if stringutil.equals_ignore_case(header_name, "content-type"):
            # WORDSNET-27609 We detect a document as MHTML only if its content type
            # is supported by our MHTML reader.
            if not is_supported_content_type(header_value):
                # If the content type is not supported, this document cannot be loaded as MHTML.
                return None
            header_found = True
        elif stringutil.equals_ignore_case(header_name, "mime-version"):
            header_found = True

        textReader.reset_read_limit()

    file_format_info = FileFormatInfo()
    file_format_info.set_load_format(LoadFormat.Mhtml)
    file_format_info.set_encoding(Encoding.ASCII)
    return file_format_info


def is_legal_header_field_name_char(ch: str) -> bool:
    # RFC 5322 header field names are too loosely defined for file format detection.
    # Analysis of common header names shows that they are composed of letters,
    # digits and hyphens, so a stricter rule is used.
    return stringutil.is_letter(ord(ch)) or stringutil.is_digit(ord(ch)) or ch == '-'


def is_legal_header_field_value_char(ch: str) -> bool:
    # RFC 5322: a field body is printable US-ASCII (32..126), SP or HTAB.
    value = ord(ch)
    return ((value >= 32) and (value <= 126)) or (value == 9)


def is_supported_content_type(contentTypeHeaderValue: str) -> bool:
    for prefix in __supported_content_type_prefixes:
        if contentTypeHeaderValue[:len(prefix)].upper() == prefix.upper():
            return True
    return False


def prepare_result(headerName: StringBuilder) -> tuple[ReadHeaderResult, str]:
    header = headerName.to_string() if headerName.length != 0 else None
    result = (ReadHeaderResult.ContainsIllegalChars
              if headerName.length != 0
              else ReadHeaderResult.EmptyLine)
    return (result, header)


def read_header_name(textReader: CustomTextReader) -> tuple[ReadHeaderResult, str]:
    wait_for_colon = False
    header_name = StringBuilder()
    header = ""
    result = ReadHeaderResult.Success
    while textReader.has_chars:
        ch = textReader.read_char()

        if ch == ' ' or ch == '\t':
            wait_for_colon = True
        elif ch == '\r':
            if textReader.has_chars:
                ch = textReader.read_char()
                if ch != '\n':
                    textReader.step_back()
            return prepare_result(header_name)
        elif ch == '\n':
            return prepare_result(header_name)
        elif ch == ':':
            header = header_name.to_string() if header_name.length != 0 else None
            if header_name.length != 0 and result == ReadHeaderResult.Success:
                return (ReadHeaderResult.Success, header)
            return (ReadHeaderResult.ContainsIllegalChars, header)
        else:
            if (not is_legal_header_field_name_char(ch)) or wait_for_colon:
                result = ReadHeaderResult.ContainsIllegalChars
            header_name.append(ch)

    return (result, header)


def read_header_value(textReader: CustomTextReader) -> str:
    has_legal_chars = False
    empty_header_value = True
    header_value = StringBuilder()

    while textReader.has_chars:
        ch = textReader.read_char()

        if ch == '\0':
            return None

        header_value.append(ch)

        if empty_header_value and not stringutil.is_white_space(ord(ch)):
            empty_header_value = False

        # Skip normal chars.
        if ch != '\\' and ch != '\r' and ch != '\n':
            if not has_legal_chars:
                has_legal_chars = is_legal_header_field_value_char(ch)
            continue

        # Get ready for reading of the next char.
        if textReader.has_chars:
            next_ch = textReader.read_char()

            # A char after '\\' must be skipped. So we don't do StepBack for it.
            if ch == '\\':
                continue

            # Zero char in text stream is an error.
            if next_ch == '\0':
                return None

            # We want to know a char after '\r' and '\n' but we don't want to consume it.
            textReader.step_back()

            # Treat this pair as one character '\n'. It will be handled during the next cycle.
            if ch == '\r' and next_ch == '\n':
                continue

            # Treat a space character after '\r' or '\n' as folded header.
            # It's a good reason to reset reading limit. May be, the header is very long.
            if next_ch == ' ' or next_ch == '\t':
                textReader.reset_read_limit()
            else:
                # FIX 8491 According to this fix, we should allow an empty line as header value.
                if not (has_legal_chars or empty_header_value):
                    return None
                # headerValue.ToString().Trim()
                text = header_value.to_string()
                start = 0
                while start < len(text) and stringutil.is_white_space(ord(text[start])):
                    start += 1
                end = len(text)
                while end > start and stringutil.is_white_space(ord(text[end - 1])):
                    end -= 1
                return text[start:end]

    return None