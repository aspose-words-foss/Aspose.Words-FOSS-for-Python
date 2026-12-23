from __future__ import annotations

import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.foundation.base import stringutil
    from dotnet.encoding import Encoding
    from dotnet.encoding import StreamReader
    from dotnet.encoding import StringReader
    from dotnet.encoding import TextReader
    from aspose.words_foss.rw.html.parser.features import Features
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.parser.htmldocumentmode import HtmlDocumentMode
    from aspose.words_foss.rw.html.parser.htmltokenizer import HtmlTokenizer
    from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor
    from aspose.words_foss.rw.html.parser.htmltreeenumerator import HtmlTreeEnumerator
    from aspose.words_foss.rw.html.parser.xhtmltreeconstructor import XhtmlTreeConstructor
else:
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    StringReader = _lazy_import(globals(), 'StringReader', 'dotnet.encoding', 'StringReader')
    TextReader = _lazy_import(globals(), 'TextReader', 'dotnet.encoding', 'TextReader')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    HtmlTokenizer = _lazy_import(globals(), 'HtmlTokenizer', 'aspose.words_foss.rw.html.parser.htmltokenizer', 'HtmlTokenizer')
    HtmlTreeConstructor = _lazy_import(globals(), 'HtmlTreeConstructor', 'aspose.words_foss.rw.html.parser.htmltreeconstructor', 'HtmlTreeConstructor')
    HtmlTreeEnumerator = _lazy_import(globals(), 'HtmlTreeEnumerator', 'aspose.words_foss.rw.html.parser.htmltreeenumerator', 'HtmlTreeEnumerator')
    XhtmlTreeConstructor = _lazy_import(globals(), 'XhtmlTreeConstructor', 'aspose.words_foss.rw.html.parser.xhtmltreeconstructor', 'XhtmlTreeConstructor')


class HtmlDocument:
    def __init__(self, root: HtmlElementNode, mode: HtmlDocumentMode) -> None:
        self.__root = root
        self.__mode = mode
        self.__default_language = HtmlDocument.get_default_language_from_meta_elements(self.__root)

    @property
    def default_language(self) -> str:
        return self.__default_language

    @staticmethod
    def get_default_language_from_meta_elements(root: HtmlElementNode) -> str:
        result = ""

        enumerator = HtmlTreeEnumerator(root)
        while enumerator.move_next():
            current = enumerator.current
            element_node = current if isinstance(current, HtmlElementNode) else None
            if enumerator.is_start and element_node is not None:
                further_result = HtmlDocument.get_pragma_set_default_language_value(element_node)
                if further_result != "":
                    result = further_result
        return result

    @staticmethod
    def get_pragma_set_default_language_value(element: HtmlElementNode) -> str:
        if element.name != "meta":
            return ""

        http_equiv_attribute = element.attributes["http-equiv"]
        if http_equiv_attribute is None or not stringutil.equals_ignore_case(
            http_equiv_attribute.value, "content-language"
        ):
            return ""

        content_attribute = element.attributes["content"]
        if content_attribute is None:
            return ""

        content = content_attribute.value
        if stringutil.contains(content, ",", False):
            return ""

        start_index = 0
        while start_index < len(content) and htmlutil.is_whitespace(content[start_index]):
            start_index += 1

        length = 0
        while (start_index + length) < len(content) and not htmlutil.is_whitespace(
            content[start_index + length]
        ):
            length += 1

        return content[start_index:start_index + length]

    @overload
    @staticmethod
    def load(stream: typing.IO[bytes], encoding: Encoding, supportedFeatures: Features, isScriptingEnabled: bool, supportSelfClosingNonHtmlTags: bool, /) -> HtmlDocument: ...
    @overload
    @staticmethod
    def load(html: str, /) -> HtmlDocument: ...
    @overload
    @staticmethod
    def load(stream: typing.IO[bytes], /) -> HtmlDocument: ...
    @overload
    @staticmethod
    def load(html: str, supportedFeatures: Features, isScriptingEnabled: bool, supportSelfClosingNonHtmlTags: bool, /) -> HtmlDocument: ...
    @overload
    @staticmethod
    def load(reader: TextReader, supportedFeatures: Features, isScriptingEnabled: bool, supportSelfClosingNonHtmlTags: bool, /) -> HtmlDocument: ...
    @staticmethod
    def load(stream: typing.IO[bytes] | str | TextReader, encoding: Encoding | Features = ..., supportedFeatures: Features | bool = ..., isScriptingEnabled: bool = ..., supportSelfClosingNonHtmlTags: bool = ..., /) -> HtmlDocument:
        # Positional forms: (stream, encoding, features, scripting, selfClosing),
        # (html, features, scripting, selfClosing), (reader, features, scripting, selfClosing),
        # (html), (stream). An omitted argument arrives as `...`.
        if isinstance(stream, str):
            with StringReader(stream) as reader:
                return HtmlDocument.load(reader, encoding, supportedFeatures, isScriptingEnabled)

        if isinstance(stream, TextReader):
            features = None if encoding is Ellipsis else encoding
            is_scripting_enabled = False if supportedFeatures is Ellipsis else supportedFeatures
            support_self_closing = False if isScriptingEnabled is Ellipsis else isScriptingEnabled
            html = stream.read_to_end()
            result = HtmlTreeConstructor.construct(
                HtmlTokenizer(html, features),
                is_scripting_enabled,
                support_self_closing,
            )
            # Recalculate boxes of HTML elements.
            result.root.build_box_layout()
            return result

        stream_encoding = Encoding.UTF8 if encoding is Ellipsis else encoding
        return HtmlDocument.load(
            StreamReader(stream, stream_encoding),
            supportedFeatures,
            isScriptingEnabled,
            supportSelfClosingNonHtmlTags,
        )

    @staticmethod
    def load_from_file(filePath: str) -> HtmlDocument:

        with StreamReader(filePath, Encoding.UTF8) as reader:
            return HtmlDocument.load(reader, None, False, False)

    @staticmethod
    def load_xhtml(stream: typing.IO[bytes]) -> HtmlDocument:
        result = XhtmlTreeConstructor.construct(stream)

        # Recalculate boxes of HTML elements.
        result.root.build_box_layout()

        return result

    @property
    def mode(self) -> HtmlDocumentMode:
        return self.__mode

    @property
    def root(self) -> HtmlElementNode:
        return self.__root