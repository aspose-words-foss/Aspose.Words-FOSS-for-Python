from __future__ import annotations

import re
from typing import overload

from dotnet.exceptions import ArgumentException
from aspose.words_foss.model.document.loadformat import LoadFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.charset import codepage
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from aspose.foundation.common.customtextreader import CustomTextReader
    from dotnet.encoding import Encoding
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.document.fileformatinfo import FileFormatInfo
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    codepage = _lazy_import(globals(), 'codepage', 'aspose.foundation.charset', 'codepage')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    FileFormatInfo = _lazy_import(globals(), 'FileFormatInfo', 'aspose.words_foss.model.document.fileformatinfo', 'FileFormatInfo')


class HtmlFormatDetector:
    __content_typet_detector: re.Pattern[str] = re.compile(r"""^['"]?([^'"; ]*)""", re.IGNORECASE)
    __charset_detector: re.Pattern[str] = re.compile(r"""charset=([^'"; ]*)""", re.IGNORECASE)

    class StringPair:
        def __init__(self) -> None:
            self.Key: str = ""
            self.Value: str = ""

    class LastTextMatcher:
        def __init__(self, textToMatch: str) -> None:
            self.__text: str = textToMatch
            self.__last_chars: list[str] = ["\x00"] * len(textToMatch)
            self.__length: int = 0
            self.__position: int = 0

        def matches_after_reading_char(self, c: str) -> bool:
            # Last read characters are stored in a fixed-size array that is used as a cycle list.
            self.__last_chars[self.__position] = c
            self.__position = (self.__position + 1) % len(self.__last_chars)
            self.__length += 1

            if self.__length < len(self.__text):
                return False

            self.__length = len(self.__text)
            # Compare last read characters with the text to find.
            for i in range(len(self.__text)):
                if self.__text[i] != self.__last_chars[(self.__position + i) % len(self.__text)]:
                    return False
            return True

    def __init__(self, textReader: CustomTextReader) -> None:
        self.__text_reader: CustomTextReader = textReader
        self.__string_builder: StringBuilder = StringBuilder()
        self.__html_confidence: int = 0
        self.__encoding = None
        self.__is_encoding_confirmed: bool = False
        self.__single_use_tags: HashSetGeneric[str] = HashSetGeneric()
        self.__single_use_tags.add("head")
        self.__single_use_tags.add("title")
        self.__single_use_tags.add("body")

    def add_attr_and_reset_read_limit_if_needed(self, attrTable: SortedStringListGeneric[str], keyValuePair: HtmlFormatDetector.StringPair) -> None:
        if keyValuePair.Key == "":
            return

        attr_name_string = keyValuePair.Key.lower()
        attr_value_string = keyValuePair.Value.lower()
        attrTable[attr_name_string] = attr_value_string

        # MS Word generates very long 'html' tag with many 'xmlns' attributes.
        # We increase read limit to find anything except them.
        if attr_name_string.startswith("xmlns:"):
            self.__text_reader.reset_read_limit()

        # WORDSNET-26054 Base64-encoded data URLs can be very long (for example, value of a 'src' attribute on an 'img'
        # tag).
        if attr_value_string.startswith("data:"):
            self.__text_reader.reset_read_limit()

    def check_content_type(self, tagAttrs: SortedStringListGeneric[str]) -> None:
        # We consider 2 cases:
        #   <meta charset="utf-8" />
        #   <meta http-equiv="Content-Type" content="text/html; charset=utf-8" />
        http_equiv = dictionaryextension.get_value_or_null(tagAttrs, "http-equiv")
        charset = dictionaryextension.get_value_or_null(tagAttrs, "charset")

        # If only one 'charset' attribute exists (HTML5: charset="utf-8")
        if charset is not None and http_equiv is None:
            self.set_encoding_safe(charset)
            self.__html_confidence = 3
            return

        if http_equiv is None or http_equiv.lower() != "content-type":
            return

        content = dictionaryextension.get_value_or_null(tagAttrs, "content")
        if content is None:
            return

        match = HtmlFormatDetector.__content_typet_detector.search(content)
        if match is not None:
            content_type = match.group(1).lower()
            if content_type == "text/html":
                self.__html_confidence = 3
        # If charset joined with content type(HTML4: content="text/html; charset=utf-8")
        match = HtmlFormatDetector.__charset_detector.search(content)
        if match is not None:
            matched_charset = match.group(1)
            self.set_encoding_safe(matched_charset)

    def check_doctype(self, doctypeAttributes: SortedStringListGeneric[str]) -> None:
        # The presence of correct HTML DOCTYPE increases the chance that the document is well-formed HTML.
        # WORDSNET-20891 If DOCTYPE of the document is malformed, it should be ignored and shouldn't increase
        # the "confidence level".
        if doctypeAttributes.count > 0 and doctypeAttributes.contains_key("html"):
            self.__html_confidence += 1

    @overload
    @staticmethod
    def detect(streamReader: CustomTextReader, /) -> FileFormatInfo: ...
    @overload
    @staticmethod
    def detect(self) -> FileFormatInfo: ...
    @staticmethod
    def detect(streamReader: CustomTextReader = ..., /) -> FileFormatInfo:
        detector = HtmlFormatDetector(streamReader)

        # Sets Draft Encoding. Should be selected by a calling class.
        detector.__encoding = detector.__text_reader.encoding

        # Precise Encoding can be found only when HTML structure is encoded by single-byte characters.
        # With UTF-8 HTML structure is encoded by single-byte characters too.
        if HtmlFormatDetector.has_multi_byte_ascii_char(detector.__encoding):
            detector.__is_encoding_confirmed = True

        # Stop if either of the following is true:
        # 1. An assumption that the stream is Html is rejected
        # 2. An assumption that the stream is Html is confirmed *AND* encoding is confirmed
        while not detector.has_decision or (detector.is_html_confirmed and not detector.__is_encoding_confirmed):
            # Text between tags is ignored but we stop cycle if read limit has been reached
            # or syntax error has been found which breaks Html structure.
            if not detector.skip_text():
                break

            # Stop if read limit has been reached or syntax error has been found.
            if not detector.process_one_tag():
                break

        file_format_info = FileFormatInfo()
        if detector.is_html_confirmed:
            file_format_info.set_load_format(LoadFormat.Html)
        # WORDSNET-22633 The detector sets the encoding even if it is unsure if the document is in HTML format.
        # In some scenarios, the calling code knows better what the format of the document is and it only needs to
        # determine its encoding.
        file_format_info.set_encoding(detector.__encoding)
        return file_format_info

    def detect_attr_key_or_value(self) -> str:
        while self.__text_reader.has_chars:
            ch = self.__text_reader.read_char()

            if stringutil.is_white_space(ord(ch)):
                continue

            if ch == "'" or ch == '"':
                return self.detect_quotation(ch)
            else:
                self.__text_reader.step_back()
                return self.detect_word()

        return ""

    def detect_attr_key_value_pair(self, keyValuePair: HtmlFormatDetector.StringPair) -> bool:

        keyValuePair.Key = self.detect_attr_key_or_value()

        if keyValuePair.Key == "":
            return False

        while self.__text_reader.has_chars:
            ch = self.__text_reader.read_char()

            if stringutil.is_white_space(ord(ch)):
                continue

            if ch == "=":
                break

            self.__text_reader.step_back()
            return True

        keyValuePair.Value = self.detect_attr_key_or_value()
        return True

    def detect_quotation(self, quoteChar: str) -> str:
        self.__string_builder.length = 0

        while self.__text_reader.has_chars:
            ch = self.__text_reader.read_char()
            if ch == quoteChar:
                break
            self.__string_builder.append(ch)

        # FIX 11573. Allow empty string.
        if self.__string_builder.length > 0:
            return self.__string_builder.to_string()
        return "empty"

    def detect_tag_end(self) -> bool:
        if not self.__text_reader.has_chars:
            return False

        ch = self.__text_reader.read_char()

        if ch == ">":
            return True

        if not self.__text_reader.has_chars:
            return False

        ch = self.__text_reader.read_char()

        return ch == ">"

    def detect_tag_name(self) -> str:
        if not self.__text_reader.has_chars:
            return ""

        ch = self.__text_reader.read_char()

        self.__string_builder.length = 0

        while self.__text_reader.has_chars:
            ch = self.__text_reader.read_char()
            if ch == "\x00":
                return ""

            if ch == ">":
                self.__text_reader.step_back()
                return self.__string_builder.to_string()

            if stringutil.is_white_space(ord(ch)):
                return self.__string_builder.to_string()

            if ch == "-" and self.__string_builder.to_string() == "!-":
                return "!--"

            self.__string_builder.append(stringutil.ascii_lower_case(ch))

        return ""

    def detect_word(self) -> str:
        self.__string_builder.length = 0

        while self.__text_reader.has_chars:
            ch = self.__text_reader.read_char()

            if stringutil.is_white_space(ord(ch)):
                break

            if ch == "/" or ch == ">" or ch == "=":
                self.__text_reader.step_back()
                break

            self.__string_builder.append(ch)

        return self.__string_builder.to_string()

    def extract_xml_encoding(self, tagAttrs: SortedStringListGeneric[str]) -> None:
        encoding = dictionaryextension.get_value_or_null(tagAttrs, "encoding")
        if encoding is None:
            return

        self.set_encoding_safe(encoding)

    def get_tag_attrs(self) -> SortedStringListGeneric[str]:
        attributes = SortedStringListGeneric()

        while True:
            key_value_pair = HtmlFormatDetector.StringPair()

            if self.detect_attr_key_value_pair(key_value_pair):
                self.add_attr_and_reset_read_limit_if_needed(attributes, key_value_pair)
            else:
                if self.detect_tag_end():
                    return attributes
                return None

    @property
    def has_decision(self) -> bool:
        return self.is_html_confirmed or (self.__html_confidence < 0)

    @staticmethod
    def has_multi_byte_ascii_char(encoding: Encoding) -> bool:
        return (
            encoding.equals(Encoding.big_endian_unicode)
            or encoding.equals(Encoding.unicode)
            or encoding.equals(Encoding.get_encoding(codepage.CodePageUtf32BE))
            or encoding.equals(Encoding.UTF32)
            or encoding.equals(Encoding.UTF7)
        )

    @property
    def is_html_confirmed(self) -> bool:
        return self.__html_confidence >= 3

    def process_one_tag(self) -> bool:
        # Uppercase/lowercase difference in tags isn't considered in detection.
        # One of purposes of the detection algorithm is to confirm Html even if it's invalid Html
        # if it cannot be treated as a file of any other supported format.
        tag_name = self.detect_tag_name()

        if tag_name in ("?xml", "!doctype", "html", "head", "title", "meta"):
            self.__text_reader.reset_read_limit()
        elif tag_name in ("/head", "body"):
            self.__text_reader.lock_reset_read_limit()
        elif tag_name == "script":
            # WORDSNET-21454 Skip all content of a Script tag. Scripts require special processing, because
            # they can contain "<" and ">" characters and their parts can be confused with HTML markup.
            return self.skip_element("</script>", ";{}")
        elif tag_name == "!--":
            return self.skip_comment()
        elif tag_name == "style":
            return self.skip_element("</style>", ";{},")
        elif tag_name == "":
            return False

        return self.process_tag_attrs(tag_name)

    def process_tag_attrs(self, tagName: str) -> bool:
        tag_attrs = self.get_tag_attrs()

        # If (tagAttrs == null), reading of the tag contents was not successful, they are too long or ill-formed.
        if tag_attrs is None:
            return False

        # WORDSNET-22697 Single-use tags should be taken into account only once. A document that uses
        # any of these tags more than once is likely not a HTML document.
        if self.__single_use_tags.contains(tagName):
            self.__single_use_tags.remove(tagName)
            self.__html_confidence += 1
            return True

        if tagName == "?xml":
            if not self.__is_encoding_confirmed:
                self.extract_xml_encoding(tag_attrs)
        elif tagName == "!doctype":
            self.check_doctype(tag_attrs)
        elif tagName == "html":
            self.__html_confidence = 3
        elif tagName in (
            "table", "tr", "td", "h1", "h2", "h3", "h4", "h5", "h6",
            "div", "p", "img", "ol", "ul",
        ):
            # AS I could add other Html tags: span, div, a, b, i, u, em, strong, img, h1-h6, p, ul, ol, li.
            # But I don't think we should open as Html any file with text looking as Html tag. It may be just a text.
            # RK I have actually added most of the above tags to fix WORDSNET-6564 where html starts with <table>.
            # andrnosk: I have added <ol> and <ul> to fix WORDSNET-8009.
            self.__html_confidence += 1
        elif tagName == "meta":
            self.__html_confidence += 1
            if not self.__is_encoding_confirmed:
                self.check_content_type(tag_attrs)

        return True

    def set_encoding_safe(self, encodingString: str) -> None:

        try:
            encoding = Encoding.get_encoding(encodingString)
            if not self.has_multi_byte_ascii_char(encoding):
                self.__encoding = encoding
                self.__is_encoding_confirmed = True
        except ArgumentException:
            # Does not throw exception. Leaves old value of the encoding.
            pass

    def skip_comment(self) -> bool:
        # Found characters of "-->" sequence.
        # Note that the dash characters of the comment start tag "<!--" are also taken into account by HTML browsers
        # when looking for the end tag. Consequently, the following sequences are all considered valid HTML comments:
        # "<!-->", "<!--->", and "<!---->". That's why the initial value of the dash character counter is 2.
        dashes_found = 2

        # WORDSNET-26980 We met a HTML document with a long URL in a comment but the read limit didn't allow us to skip
        # such a long comment and HTML format detection failed. Now we reset the read limit a number of times in order to
        # increase it and let the detector sucessfully skip long HTML comments. The repeat number was chosen arbitrarily
        # and can be changed as necessary.
        for _ in range(3):
            while self.__text_reader.has_chars:
                ch = self.__text_reader.read_char()

                if ch == "-":
                    dashes_found += 1
                elif ch == ">":
                    if dashes_found >= 2:
                        return True
                    dashes_found = 0
                elif ch == "\r" or ch == "\n":
                    self.__text_reader.reset_read_limit()
                    dashes_found = 0
                else:
                    dashes_found = 0
            self.__text_reader.reset_read_limit()

        return False

    def skip_element(self, endTag: str, delimiters: str) -> bool:
        end_tag_matcher = HtmlFormatDetector.LastTextMatcher(endTag)

        while self.__text_reader.has_chars:
            ch = self.__text_reader.read_char()

            if end_tag_matcher.matches_after_reading_char(stringutil.ascii_lower_case(ch)):
                self.__text_reader.reset_read_limit()
                return True

            # Splits the whole block into parts to fit into the read limit. This is a very simplified validity check
            # for content of the element, which allows us to skip large elements without hitting the read limit.
            # We keep reading element's content while it looks valid.
            if delimiters.find(ch) != -1:
                self.__text_reader.reset_read_limit()

        return False

    def skip_text(self) -> bool:
        while self.__text_reader.has_chars:
            ch = self.__text_reader.read_char()
            if ch == "<":
                self.__text_reader.step_back()
                return True
            if ch == ">":
                return False

        return False