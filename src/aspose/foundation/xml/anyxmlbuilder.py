from __future__ import annotations

import datetime
import typing
from typing import overload

from aspose.foundation.xml.ianyxmlbuilder import IAnyXmlBuilder
from aspose.foundation.io.streamutil import copy_stream_to_byte_array
from aspose.foundation.base.stringutil import has_chars
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml.base64splitter import Base64Splitter
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StreamReader
    from dotnet.encoding import StringBuilder
    from dotnet.encoding import StringReader
    from dotnet.encoding import TextReader
    from dotnet.encoding import UTF8Encoding
    from dotnet.encoding import streams
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.common.formatterpal import date_time_to_xml_utc
    from aspose.foundation.common.formatterpal import int_to_xml
    from aspose.foundation.bidi.stringutf32enumerator import StringUtf32Enumerator
    from aspose.foundation.bidi.unicodeutil import append_utf_32
    from aspose.foundation.xml.xmlutilpal import create_xml_text_writer
else:
    Base64Splitter = _lazy_import(globals(), 'Base64Splitter', 'aspose.foundation.xml.base64splitter', 'Base64Splitter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    StringReader = _lazy_import(globals(), 'StringReader', 'dotnet.encoding', 'StringReader')
    TextReader = _lazy_import(globals(), 'TextReader', 'dotnet.encoding', 'TextReader')
    UTF8Encoding = _lazy_import(globals(), 'UTF8Encoding', 'dotnet.encoding', 'UTF8Encoding')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    date_time_to_xml_utc = _lazy_import(globals(), 'date_time_to_xml_utc', 'aspose.foundation.common.formatterpal', 'date_time_to_xml_utc')
    int_to_xml = _lazy_import(globals(), 'int_to_xml', 'aspose.foundation.common.formatterpal', 'int_to_xml')
    StringUtf32Enumerator = _lazy_import(globals(), 'StringUtf32Enumerator', 'aspose.foundation.bidi.stringutf32enumerator', 'StringUtf32Enumerator')
    append_utf_32 = _lazy_import(globals(), 'append_utf_32', 'aspose.foundation.bidi.unicodeutil', 'append_utf_32')
    create_xml_text_writer = _lazy_import(globals(), 'create_xml_text_writer', 'aspose.foundation.xml.xmlutilpal', 'create_xml_text_writer')


def _xml_close_open_tag(w):
    if w._open:
        w._open = False
        w._write(">")


def _xml_raw(w, text):
    _xml_close_open_tag(w)
    w._write(text)
    if w._mixed:
        w._mixed[-1] = True
    w._last = "text"


def _xml_begin_node(w, depth):
    _xml_close_open_tag(w)
    if w._indented and w._last is not None:
        if depth == 0:
            w._write("\r\n")
        elif not w._mixed[-1]:
            w._write("\r\n" + w._indent_char * (w._indentation * depth))


def _xml_text_escape(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _xml_attr_escape(text):
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("\n", "&#xA;")
        .replace("\r", "&#xD;")
    )


class AnyXmlBuilder(IAnyXmlBuilder):
    __new_line: str = "\r\n"

    @overload
    def __init__(self, stream: typing.IO[bytes], encoding: Encoding, isPrettyFormat: bool, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], isPrettyFormat: bool, /) -> None: ...
    def __init__(self, stream: typing.IO[bytes], encoding: Encoding | bool, isPrettyFormat: bool = ..., /) -> None:
        self.__string_enumerator = StringUtf32Enumerator("")
        if isinstance(encoding, bool):
            isPrettyFormat = encoding
            encoding = UTF8Encoding(False)
        if isPrettyFormat is ...:
            isPrettyFormat = False

        code_page_utf7 = 65000
        utf7_bom = [0x2B, 0x2F, 0x76, 0x38, 0x2D]
        if encoding.code_page == code_page_utf7:
            bom = encoding.get_preamble()
            if len(bom) == 0:
                bom = utf7_bom
                streams.write(stream, bom, 0, len(bom))

        self.__xml_writer = create_xml_text_writer(stream, encoding)
        writer = self.__xml_writer
        writer._stream = stream
        writer._encoding_name = encoding.web_name
        writer._open = False
        writer._last = None
        writer._mixed = []
        writer._indented = False
        writer._indentation = 2
        writer._indent_char = " "
        if isPrettyFormat:
            writer._indented = True
            writer._indentation = 1
            writer._indent_char = "\t"

        self.__xml_chars_filter = StringBuilder(2048)
        self.debug_init_stack_of_names()
        self.__depth = 0
        self.__indentation_level = 0
        self.__after_indented_raw_content = False

    @property
    def base_stream(self) -> typing.IO[bytes]:
        return self.__xml_writer._stream

    def debug_init_stack_of_names(self) -> None:
        self.__stack_of_names = []

    @staticmethod
    def debug_one_of_list_matching_nodes(elementName: str) -> bool:
        return (elementName == "ol") or (elementName == "ul")

    @staticmethod
    def debug_one_of_paragraph_matching_nodes(elementName: str) -> bool:
        return elementName in ("p", "li", "h1", "h2", "h3", "h4", "h5", "h6")

    def debug_pop_element_name(self, elementName: str) -> None:
        if len(self.__stack_of_names) <= 0:
            raise InvalidOperationException("Stack of names empty.")

        closing = self.__stack_of_names.pop()
        if elementName is not None and has_chars(elementName):
            closing_element_name = closing
            if self.debug_one_of_paragraph_matching_nodes(closing_element_name):
                if not self.debug_one_of_paragraph_matching_nodes(elementName):
                    raise InvalidOperationException("DebugOneOfParagraphMatchingNodes " + elementName)
            elif self.debug_one_of_list_matching_nodes(closing_element_name):
                if not self.debug_one_of_list_matching_nodes(elementName):
                    raise InvalidOperationException("DebugOneOfListMatchingNodes " + elementName)
            else:
                if closing_element_name != elementName:
                    raise InvalidOperationException(
                        "Closing tag does not match expected " + closing_element_name + " " + elementName
                    )

    def debug_push_element_name(self, elementName: str) -> None:
        self.__stack_of_names.append(elementName)

    def end_document(self) -> None:
        while self.__depth > 0:
            self.end_element()
        self.flush()

    @overload
    def end_element(self) -> None: ...
    @overload
    def end_element(self, elementName: str, /) -> None: ...
    @overload
    def end_element(self, elementName: str, alwaysWriteFullEndTag: bool, /) -> None: ...
    def end_element(self, elementName: str = ..., alwaysWriteFullEndTag: bool = ..., /) -> None:
        if elementName is ...:
            elementName = None
        if alwaysWriteFullEndTag is ...:
            alwaysWriteFullEndTag = False

        self.__depth = max(self.__depth - 1, 0)

        closing = self.__stack_of_names[-1] if self.__stack_of_names else None
        self.debug_pop_element_name(elementName)
        if self.pretty_format:
            self.__indentation_level = max(self.__indentation_level - 1, 0)
        self.restore_indentation_after_indented_raw_content_if_needed()

        writer = self.__xml_writer
        mixed = writer._mixed.pop() if writer._mixed else False
        if writer._open:
            writer._open = False
            if alwaysWriteFullEndTag:
                writer._write(">")
                if writer._indented and not mixed:
                    writer._write("\r\n" + writer._indent_char * (writer._indentation * self.__depth))
                writer._write("</" + closing + ">")
            else:
                writer._write(" />")
        else:
            if writer._indented and not mixed:
                writer._write("\r\n" + writer._indent_char * (writer._indentation * self.__depth))
            writer._write("</" + closing + ">")
        writer._last = "end"

    def filter_invalid_xml_chars(self, text: str) -> str:
        if not self.has_invalid_chars(text):
            return text

        self.__xml_chars_filter.length = 0
        for ch in text:
            utf32_char = ord(ch)
            if AnyXmlBuilder.is_valid_xml_char(utf32_char):
                append_utf_32(self.__xml_chars_filter, utf32_char)

        return self.__xml_chars_filter.to_string()

    def flush(self) -> None:
        self.__xml_writer._flush()

    @overload
    def full_end_element(self) -> None: ...
    @overload
    def full_end_element(self, elementName: str, /) -> None: ...
    def full_end_element(self, elementName: str = ..., /) -> None:
        if elementName is ...:
            elementName = None
        self.end_element(elementName, True)

    def has_invalid_chars(self, text: str) -> bool:
        if text is None or not has_chars(text):
            return False

        self.__string_enumerator.set_text(text)
        for ch in text:
            if not self.is_valid_xml_char(ord(ch)):
                return True

        return False

    @staticmethod
    def is_valid_xml_char(utf32Char: int) -> bool:
        return (
            (utf32Char == 0x0009)
            or (utf32Char == 0x000a)
            or (utf32Char == 0x000d)
            or ((utf32Char >= 0x0020) and (utf32Char <= 0xd7ff))
            or ((utf32Char >= 0xe000) and (utf32Char <= 0xfffd))
            or ((utf32Char >= 0x10000) and (utf32Char <= 0x10FFFF))
        )

    @property
    def pretty_format(self) -> bool:
        return self.__xml_writer._indented

    @pretty_format.setter
    def pretty_format(self, value: bool) -> None:
        self.__xml_writer._indented = value

    def restore_indentation_after_indented_raw_content_if_needed(self) -> None:
        if self.__after_indented_raw_content:
            writer = self.__xml_writer
            _xml_raw(writer, self.__new_line)
            indentation = writer._indent_char * (writer._indentation * self.__indentation_level)
            _xml_raw(writer, indentation)
            self.__after_indented_raw_content = False

    @overload
    def start_document(self, rootElementName: str, /) -> None: ...
    @overload
    def start_document(self) -> None: ...
    @overload
    def start_document(self, standalone: bool, /) -> None: ...
    @overload
    def start_document(self, rootElementName: str, standalone: bool, /) -> None: ...
    def start_document(self, rootElementName: str | bool = ..., standalone: bool = ..., /) -> None:
        root = rootElementName
        flag = standalone
        if isinstance(root, bool):
            flag = root
            root = ...
        if flag is ...:
            flag = True if root is not ... else None

        writer = self.__xml_writer
        text = '<?xml version="1.0" encoding="' + writer._encoding_name + '"'
        if flag is not None:
            text += ' standalone="yes"' if flag else ' standalone="no"'
        text += "?>"
        writer._write(text)
        writer._last = "declaration"

        if root is not ...:
            self.start_element(root)

    @overload
    def start_element(self, elementName: str, /) -> None: ...
    @overload
    def start_element(self, elementName: str, forceNoPrettyFormatForChildren: bool, /) -> None: ...
    def start_element(self, elementName: str, forceNoPrettyFormatForChildren: bool = ..., /) -> None:
        if forceNoPrettyFormatForChildren is ...:
            forceNoPrettyFormatForChildren = False

        self.restore_indentation_after_indented_raw_content_if_needed()

        writer = self.__xml_writer
        _xml_begin_node(writer, self.__depth)
        writer._write("<" + elementName)
        writer._open = True
        writer._last = "start"
        writer._mixed.append(False)

        self.debug_push_element_name(elementName)

        self.__depth += 1
        if self.pretty_format and not forceNoPrettyFormatForChildren:
            self.__indentation_level += 1

    def write_attribute_string(self, name: str, value: str) -> None:
        writer = self.__xml_writer
        if not writer._open:
            raise InvalidOperationException("An attribute can only be written inside a start element.")
        filtered = "" if value is None else self.filter_invalid_xml_chars(value)
        writer._write(" " + name + '="' + _xml_attr_escape(filtered) + '"')

    def write_attribute_string_if_not_default(self, name: str, value: str, defaultValue: str) -> None:
        if value == defaultValue:
            return

        self.write_attribute_string(name, value)

    @overload
    def write_base_64(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def write_base_64(self, buffer: list[int], index: int, count: int, /) -> None: ...
    def write_base_64(self, stream: typing.IO[bytes] | list[int], index: int = ..., count: int = ..., /) -> None:
        if index is ...:
            if isinstance(stream, MemoryStream):
                self.write_base_64(stream.get_buffer(), 0, int(streams.length(stream)))
            else:
                data = copy_stream_to_byte_array(stream)
                self.write_base_64(data, 0, int(streams.length(stream)))
        else:
            splitter = Base64Splitter(stream, index, count)
            while not splitter.is_eof:
                self.write_string(splitter.get_next())
                _xml_close_open_tag(self.__xml_writer)
                self.__xml_writer._write(self.__new_line)

    def write_comment(self, text: str) -> None:
        writer = self.__xml_writer
        _xml_begin_node(writer, self.__depth)
        writer._write("<!--" + text + "-->")
        writer._last = "end"

    @overload
    def write_element(self, elementName: str, value: str, /) -> None: ...
    @overload
    def write_element(self, elementName: str, value: int, /) -> None: ...
    def write_element(self, elementName: str, value: str | int, /) -> None:
        if isinstance(value, int):
            value = int_to_xml(value)
        self.start_element(elementName)
        self.write_string(value)
        self.end_element()

    def write_empty_element(self, elementName: str) -> None:
        self.write_element(elementName, None)

    @overload
    def write_optional_element(self, elementName: str, value: str, /) -> None: ...
    @overload
    def write_optional_element(self, elementName: str, value: datetime.datetime, /) -> None: ...
    def write_optional_element(self, elementName: str, value: str | datetime.datetime, /) -> None:
        if isinstance(value, datetime.datetime):
            if value.year > 1:
                self.write_element(elementName, date_time_to_xml_utc(value))
        elif value is not None and has_chars(value):
            self.write_element(elementName, value)

    def write_processing_instruction(self, name: str, text: str) -> None:
        writer = self.__xml_writer
        _xml_begin_node(writer, self.__depth)
        writer._write("<?" + name + ((" " + text) if text else "") + "?>")
        writer._last = "end"

    @overload
    def write_raw(self, text: str, /) -> None: ...
    @overload
    def write_raw(self, text: str, indentLinesIfFormattingEnabled: bool, /) -> None: ...
    @overload
    def write_raw(self, textStream: typing.IO[bytes], indentLinesIfFormattingEnabled: bool, /) -> None: ...
    @overload
    def write_raw(self, textReader: TextReader, indentLines: bool, /) -> None: ...
    def write_raw(self, text: str | typing.IO[bytes] | TextReader, indentLinesIfFormattingEnabled: bool = ..., /) -> None:
        indent = False if indentLinesIfFormattingEnabled is ... else indentLinesIfFormattingEnabled
        writer = self.__xml_writer
        if isinstance(text, str):
            if text is None:
                return
            if indent:
                self.__write_raw_reader(StringReader(text), True)
            else:
                _xml_raw(writer, text)
        elif isinstance(text, TextReader):
            self.__write_raw_reader(text, indent)
        else:
            self.__write_raw_reader(StreamReader(text, Encoding.UTF8), indent)

    def __write_raw_reader(self, textReader: TextReader, indentLines: bool) -> None:
        writer = self.__xml_writer
        # Do not write anything if the reader is empty.
        if textReader.peek() == -1:
            return

        if indentLines:
            indentation = writer._indent_char * (writer._indentation * self.__indentation_level)

            is_multiline = False
            line = textReader.read_line()
            while line is not None:
                if is_multiline or self.pretty_format:
                    _xml_raw(writer, self.__new_line)
                    _xml_raw(writer, indentation)
                _xml_raw(writer, line)

                line = textReader.read_line()
                is_multiline = True

            self.__after_indented_raw_content = self.pretty_format
        else:
            _xml_raw(writer, textReader.read_to_end())

    def write_string(self, value: str) -> None:
        text = None if value is None else self.filter_invalid_xml_chars(value)
        if not text:
            return
        _xml_raw(self.__xml_writer, _xml_text_escape(text))

    def write_string_convert_special_characters(self, value: str) -> None:
        self.write_string(value.replace("\r\n", "\n").replace("\r", "_x000D_").replace("\n", "\r\n"))